# Preparazione dati: nessuna mutazione implicita, nessuna formula nel motore server.
def _pj_numeric_library():
    # Attivazione offline e isolata tramite il catalogo comune alle due analisi.
    library = mzpjUseLibrary('pj_numeric')
    if not getattr(library,'_pj_backend_selected',False):
        native = next((item for item in globals().get('_pj_native_catalog',{}).get('libraries',[])
                       if item['module']=='pj_stats_rust'),None)
        if native is not None and _pj_native_available(native):
            library._native_loader = lambda: mzpjUseLibrary('pj_stats_rust')
        library._pj_backend_selected = True
    return library

def _pj_data_vector(values, label):
    from collections.abc import Mapping
    if isinstance(values, (str, bytes, Mapping)):
        raise TypeError(f'{label} must be a one-dimensional sequence.')
    try:
        return list(values)
    except TypeError:
        raise TypeError(f'{label} must be a one-dimensional sequence.') from None


def _pj_data_scalar(value):
    import math
    from numbers import Real, Integral
    if value is None or isinstance(value, (str, bool)):
        return value
    if np is not None and isinstance(value, np.bool_):
        return bool(value)
    if isinstance(value, Integral):
        return int(value)
    if isinstance(value, Real):
        value = float(value)
        if math.isnan(value):
            return None
        if math.isfinite(value):
            return value
    raise TypeError('Values must be strings, finite numbers, booleans or missing values.')


def _pj_data_numeric(values, label):
    import math
    from numbers import Real
    cleaned = []
    for value in _pj_data_vector(values, label):
        if value is None:
            cleaned.append(float('nan'))
        elif isinstance(value, Real) and not isinstance(value, bool):
            value = float(value)
            if math.isinf(value):
                raise ValueError(f'{label} contains an infinite value.')
            cleaned.append(value)
        else:
            raise TypeError(f'{label} must contain numeric values or missing values; booleans are not numeric inputs.')
    return cleaned


def _pj_data_groups(length, by):
    if by is None:
        return [list(range(length))]
    groups = _pj_data_vector(by, 'by')
    if len(groups) != length:
        raise ValueError('by must have the same number of rows as values.')
    positions = {}
    for index, value in enumerate(groups):
        value = _pj_data_scalar(value)
        # Gruppo mancante: risultato mancante, non gruppo statistico aggiuntivo.
        if value is not None:
            positions.setdefault(value, []).append(index)
    return list(positions.values())


def _pj_recode(values, mapping, *, unmatched='keep'):
    from collections.abc import Mapping
    if not isinstance(mapping, Mapping):
        raise TypeError('mapping must be a dictionary of old values to new values.')
    if unmatched not in ('keep', 'missing', 'raise'):
        raise ValueError("unmatched must be 'keep', 'missing' or 'raise'.")
    rules = {_pj_data_scalar(key): _pj_data_scalar(value) for key, value in mapping.items()}
    result = []
    for value in _pj_data_vector(values, 'values'):
        value = _pj_data_scalar(value)
        if value in rules:
            result.append(rules[value])
        elif value is None or unmatched == 'missing':
            result.append(None)
        elif unmatched == 'raise':
            raise ValueError(f'No recoding rule for {value!r}.')
        else:
            result.append(value)
    return result


def _pj_row_statistic(dataset, columns, *, statistic='mean', reverse=None, bounds=None, min_valid=None, ddof=1, mad_scale=1):
    import math
    import statistics
    from collections.abc import Mapping
    from numbers import Integral
    if not isinstance(dataset, Mapping):
        raise TypeError('dataset must be a dictionary of columns, such as data.')
    columns = _pj_data_vector(columns, 'columns')
    if not columns or any(not isinstance(c, str) for c in columns) or len(set(columns)) != len(columns):
        raise ValueError('columns must contain distinct column names.')
    if any(c not in dataset for c in columns):
        raise ValueError('Some score columns are missing from data.')
    method = statistic
    if method not in ('mean', 'sum', 'sd', 'var', 'median', 'mad', 'min', 'max', 'range', 'n'):
        raise ValueError('statistic must be mean, sum, sd, var, median, mad, min, max, range or n.')
    if isinstance(ddof, bool) or not isinstance(ddof, Integral) or ddof < 0:
        raise ValueError('ddof must be a non-negative integer.')
    minimum = len(columns) if min_valid is None else min_valid
    if isinstance(minimum, bool) or not isinstance(minimum, Integral) or not 1 <= minimum <= len(columns):
        raise ValueError('min_valid must be between 1 and the number of score columns.')
    reverse = [] if reverse is None else _pj_data_vector(reverse, 'reverse')
    if any(c not in columns for c in reverse) or len(set(reverse)) != len(reverse):
        raise ValueError('reverse must contain distinct names from columns.')
    if reverse and bounds is None:
        raise ValueError('bounds=(minimum, maximum) is required for reverse scoring.')
    limits = None
    if bounds is not None:
        limits = _pj_data_numeric(bounds, 'bounds')
        if len(limits) != 2 or not all(math.isfinite(v) for v in limits) or limits[0] >= limits[1]:
            raise ValueError('bounds must contain two finite values with minimum < maximum.')
    arrays = [_pj_data_numeric(dataset[c], c) for c in columns]
    if any(len(a) != len(arrays[0]) for a in arrays):
        raise ValueError('Score columns must have the same number of rows.')
    for column, array in zip(columns, arrays):
        if limits is not None and any(v < limits[0] or v > limits[1] for v in array):
            raise ValueError(f'{column} contains values outside bounds.')
        if column in reverse:
            array[:] = [sum(limits)-v for v in array]
    lib = _pj_numeric_library()
    if method == 'mad':
        lib.median_abs_deviation([], mad_scale)  # Valida anche se tutte le righe sono mancanti.
    result = []
    for row in zip(*arrays):
        selected = [v for v in row if not math.isnan(v)]
        if method == 'n':
            result.append(len(selected)); continue
        if len(selected) < minimum or (method in ('sd','var') and len(selected) <= ddof):
            result.append(None); continue
        try:
            if method == 'mean': score = lib.mean(selected)
            elif method == 'sum': score = math.fsum(selected)
            elif method == 'sd': score = lib.stdev(selected,ddof)
            elif method == 'var': score = lib.variance(selected,ddof)
            elif method == 'median': score = statistics.median(selected)
            elif method == 'mad': score = lib.median_abs_deviation(selected,mad_scale)
            elif method == 'min': score = min(selected)
            elif method == 'max': score = max(selected)
            else: score = max(selected)-min(selected)
        except OverflowError:
            raise ValueError('Score computation produced an infinite value.') from None
        if not math.isfinite(score):
            raise ValueError('Score computation produced an infinite value.')
        result.append(float(score))
    return result


def _pj_standardize(values, *, by=None, ddof=1, center=True, scale=True, on_constant='missing'):
    import math
    from numbers import Integral
    if isinstance(ddof, bool) or not isinstance(ddof, Integral) or ddof < 0:
        raise ValueError('ddof must be a non-negative integer.')
    if not isinstance(center, bool) or not isinstance(scale, bool):
        raise TypeError('center and scale must be True or False.')
    if on_constant not in ('missing', 'raise'):
        raise ValueError("on_constant must be 'missing' or 'raise'.")
    array = _pj_data_numeric(values, 'values')
    lib = _pj_numeric_library()
    result = [None] * len(array)
    for group in _pj_data_groups(len(array), by):
        indices = [i for i in group if not math.isnan(array[i])]
        if not indices:
            continue
        selected = [array[i] for i in indices]
        denominator = 1.0
        if scale:
            denominator = lib.stdev(selected,ddof) if len(indices) > ddof else 0.0
            if denominator == 0 or not math.isfinite(denominator):
                if on_constant == 'raise':
                    raise ValueError('Standardization requires enough observations and a positive finite standard deviation in each group.')
                continue
        origin = lib.mean(selected) if center else 0.
        transformed = [(v-origin)/denominator for v in selected]
        for index, value in zip(indices, transformed):
            if not math.isfinite(value):
                raise ValueError('Standardization produced a non-finite value.')
            result[index] = float(value)
    return result


def _pj_rank(values, *, by=None, method='average', descending=False):
    import math
    if method not in ('average', 'min', 'max', 'dense', 'ordinal'):
        raise ValueError('method must be average, min, max, dense or ordinal.')
    if not isinstance(descending, bool):
        raise TypeError('descending must be True or False.')
    array = _pj_data_numeric(values, 'values')
    lib = _pj_numeric_library()
    result = [None] * len(array)
    for group in _pj_data_groups(len(array), by):
        indices = [i for i in group if not math.isnan(array[i])]
        selected = [-array[i] if descending else array[i] for i in indices]
        ranks = lib.rankdata(selected,method=method)
        for index, rank in zip(indices, ranks):
            result[index] = float(rank)
    return result
