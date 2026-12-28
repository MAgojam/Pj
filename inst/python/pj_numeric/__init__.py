"""Calcolo numerico portabile Pj: liste e scalari, senza NumPy o SciPy.

API limitata ed esplicita, non compatibilita' con ndarray o scipy.stats.
Le funzioni speciali usano mpmath incluso da Pj; nessuna installazione online.
"""
import math
import statistics
import sys
from numbers import Integral, Real

__version__ = '0.1.0'
_native_backend = None
_native_loader = None
__all__ = ['numeric', 'mean', 'variance', 'stdev', 'quantile', 'rankdata',
           'median_abs_deviation', 'normal_ppf', 'normal_sf', 'student_ppf',
           'student_sf', 'chi2_sf', 'f_sf', 'hedges_correction', 'linspace',
           'dot', 'matmul', 'transpose', 'ols']


def _use_native_backend(backend):
    # Il servizio sceglie il backend dal catalogo verificato, mai dal PATH.
    required = ('t_sf','t_quantile','chi2_sf','f_sf')
    if not all(callable(getattr(backend,name,None)) for name in required):
        raise ValueError('The selected native backend lacks required distribution functions.')
    global _native_backend
    _native_backend = backend


def _native():
    global _native_loader
    if _native_backend is None and _native_loader is not None:
        loader = _native_loader
        _use_native_backend(loader())
        _native_loader = None
    return _native_backend


def numeric(values):
    """Copia una sequenza numerica: None diventa NaN, bool/testo/inf rifiutati."""
    if isinstance(values, (str, bytes, dict)):
        raise TypeError('Expected a one-dimensional numeric sequence.')
    result = []
    for value in values:
        if value is None:
            result.append(math.nan)
        elif isinstance(value, Real) and not isinstance(value, bool):
            value = float(value)
            if math.isinf(value):
                raise ValueError('Infinite values are not supported.')
            result.append(value)
        else:
            raise TypeError('Expected numeric values or missing values; booleans are not numeric inputs.')
    return result


def mean(values):
    return statistics.fmean(values)


def variance(values, ddof=1):
    values = list(values)
    if isinstance(ddof, bool) or not isinstance(ddof, Integral) or ddof < 0:
        raise ValueError('ddof must be a non-negative integer.')
    if len(values) <= ddof:
        return math.nan
    center = mean(values)
    deviations = [x-center for x in values]
    # Correzione del piccolo errore nella centratura, come nella varianza a due passi.
    return max(0., (math.fsum(x*x for x in deviations) -
                    math.fsum(deviations)**2/len(values))/(len(values)-ddof))


def stdev(values, ddof=1):
    return math.sqrt(variance(values, ddof))


def quantile(values, probability):
    """Interpolazione lineare (tipo 7), con probabilita' scalare in [0,1]."""
    values = sorted(values)
    if not values or isinstance(probability, bool) or not 0 <= probability <= 1:
        raise ValueError('A nonempty sample and a probability in [0, 1] are required.')
    position = (len(values)-1)*probability
    index = math.floor(position)
    weight = position-index
    return values[index] if index == len(values)-1 else (1-weight)*values[index]+weight*values[index+1]


def rankdata(values, method='average'):
    """Ranghi stabili da 1; input finito, nessun riordinamento del risultato."""
    values = numeric(values)
    if any(not math.isfinite(x) for x in values):
        raise ValueError('rankdata requires finite values; remove missing values first.')
    if method not in ('average', 'min', 'max', 'dense', 'ordinal'):
        raise ValueError('Unknown ranking method.')
    order = sorted(range(len(values)), key=values.__getitem__)
    result = [0.]*len(values)
    if method == 'ordinal':
        for rank, index in enumerate(order, 1):
            result[index] = float(rank)
        return result
    start, dense = 0, 1
    while start < len(order):
        end = start+1
        while end < len(order) and values[order[end]] == values[order[start]]:
            end += 1
        rank = {'average': (start+1+end)/2, 'min': start+1,
                'max': end, 'dense': dense}[method]
        for index in order[start:end]:
            result[index] = float(rank)
        start, dense = end, dense+1
    return result


def median_abs_deviation(values, scale=1):
    values = list(values)
    if scale == 'normal':
        scale = normal_ppf(.75)
    if isinstance(scale, bool) or not isinstance(scale, Real) or not math.isfinite(scale) or scale <= 0:
        raise ValueError('MAD scale must be normal or a positive finite divisor.')
    if not values:
        return math.nan
    center = statistics.median(values)
    return statistics.median(abs(x-center) for x in values)/scale


def _positive(value, label):
    if isinstance(value, bool) or not isinstance(value, Real) or not math.isfinite(value) or value <= 0:
        raise ValueError(label+' must be positive and finite.')
    return float(value)


def _context():
    # Un contesto privato non cambia la precisione scelta dallo script utente.
    import mpmath
    context = mpmath.mp.clone()
    context.dps = 35
    return context


def normal_ppf(probability):
    if isinstance(probability, bool) or not isinstance(probability, Real) or not 0 <= probability <= 1:
        raise ValueError('Probability must be in [0, 1].')
    if probability in (0, 1):
        return -math.inf if probability == 0 else math.inf
    return statistics.NormalDist().inv_cdf(probability)


def normal_sf(value):
    return math.erfc(float(value)/math.sqrt(2))/2


def student_sf(value, df):
    df = _positive(df, 'df')
    value = float(value)
    if math.isnan(value):
        return math.nan
    if math.isinf(value):
        return 0. if value > 0 else 1.
    backend = _native()
    if backend is not None:
        return float(backend.t_sf(value,df))
    ctx = _context()
    x = ctx.mpf(value)
    tail = ctx.betainc(df/2, .5, 0, ctx.mpf(df)/(df+x*x), regularized=True)/2
    return float(tail if value >= 0 else 1-tail)


def student_ppf(probability, df):
    df = _positive(df, 'df')
    if isinstance(probability, bool) or not isinstance(probability, Real) or not 0 <= probability <= 1:
        raise ValueError('Probability must be in [0, 1].')
    if probability in (0, 1):
        return -math.inf if probability == 0 else math.inf
    if probability == .5:
        return 0.
    backend = _native()
    if backend is not None:
        return float(backend.t_quantile(probability,df))
    target = probability if probability < .5 else 1-probability
    low, high = 0., 1.
    while student_sf(high, df) > target:
        high *= 2
        if not math.isfinite(high):
            raise ValueError('Student quantile exceeds the supported float range.')
    for _ in range(110):
        middle = low+(high-low)/2
        if middle in (low, high):
            break
        if student_sf(middle, df) > target:
            low = middle
        else:
            high = middle
    result = low+(high-low)/2
    return -result if probability < .5 else result


def chi2_sf(value, df):
    df = _positive(df, 'df')
    value = float(value)
    if value <= 0:
        return 1.
    backend = _native()
    if backend is not None:
        return float(backend.chi2_sf(value,df))
    ctx = _context()
    return float(ctx.gammainc(df/2, ctx.mpf(value)/2, ctx.inf, regularized=True))


def f_sf(value, dfn, dfd):
    dfn, dfd = _positive(dfn, 'dfn'), _positive(dfd, 'dfd')
    value = float(value)
    if value <= 0:
        return 1.
    backend = _native()
    if backend is not None:
        return float(backend.f_sf(value,dfn,dfd))
    ctx = _context()
    return float(ctx.betainc(dfd/2, dfn/2, 0, ctx.mpf(dfd)/(dfd+ctx.mpf(dfn)*value), regularized=True))


def hedges_correction(df):
    df = _positive(df, 'df')
    if df <= 1:
        raise ValueError('Hedges correction requires df > 1.')
    ctx = _context()
    x = ctx.mpf(df)/2
    return float(ctx.exp(ctx.loggamma(x)-ctx.log(x)/2-ctx.loggamma(x-.5)))


def linspace(start, stop, count):
    if isinstance(count, bool) or not isinstance(count, Integral) or count < 2:
        raise ValueError('count must be an integer >= 2.')
    return [float(start)+(float(stop)-float(start))*i/(count-1) for i in range(count-1)]+[float(stop)]


def dot(left, right):
    if len(left) != len(right):
        raise ValueError('Vector dimensions do not match.')
    return math.fsum(a*b for a,b in zip(left, right))


def transpose(matrix):
    if matrix and any(len(row) != len(matrix[0]) for row in matrix):
        raise ValueError('A rectangular matrix is required.')
    return [list(column) for column in zip(*matrix)]


def matmul(left, right):
    columns = transpose(right)
    return [[dot(row, column) for column in columns] for row in left]


def _qr_columns(matrix, require_rank=False):
    n,p = len(matrix),len(matrix[0])
    q,r = [],[[0.]*p for _ in range(p)]
    for j,column in enumerate(transpose(matrix)):
        v = list(column)
        for _ in range(2):
            for k,basis in enumerate(q):
                projection = dot(basis,v)
                r[k][j] += projection
                v = [a-projection*b for a,b in zip(v,basis)]
        length = math.hypot(*v)
        if require_rank and length <= math.hypot(*column)*max(n,p)*sys.float_info.epsilon:
            raise ValueError('The interaction design is rank-deficient or too ill-conditioned; remove redundant predictors/covariates.')
        r[j][j] = length
        q.append([a/length for a in v] if length else [0.]*n)
    return q,r


def ols(design, response, covariance='OLS'):
    """QR ridotta a due passaggi; OLS/HC3 e controllo SVD della piccola R.

    Nessuna matrice n per n e nessuna inversione delle equazioni normali.
    Restituisce coefficienti, covarianza, fattore degli SE e diagnostica.
    """
    x, y = [numeric(row) for row in design], numeric(response)
    n = len(x)
    p = len(x[0]) if n else 0
    if not p or n <= p or len(y) != n or any(len(row) != p for row in x):
        raise ValueError('OLS requires a rectangular design, matching response and n > p.')
    if any(not math.isfinite(v) for row in x for v in row) or any(not math.isfinite(v) for v in y):
        raise ValueError('OLS inputs must be finite.')
    if covariance not in ('OLS', 'HC3'):
        raise ValueError('covariance must be OLS or HC3.')
    # La riortogonalizzazione evita la perdita di ortogonalita' del singolo passo.
    q,r = _qr_columns(x,require_rank=True)
    ctx = _context()
    singular = ctx.svd_r(ctx.matrix(r), compute_uv=False)
    condition = float(singular[0]/singular[p-1])
    if condition > 1e10 or condition*max(n,p)*sys.float_info.epsilon >= 1:
        raise ValueError('The interaction design is rank-deficient or too ill-conditioned; remove redundant predictors/covariates.')
    def solve(vector):
        result = [0.]*p
        for i in range(p-1, -1, -1):
            result[i] = (vector[i]-dot(r[i][i+1:], result[i+1:]))/r[i][i]
        return result
    inverse = transpose([solve([float(i==j) for i in range(p)]) for j in range(p)])
    beta = solve([dot(column,y) for column in q])
    residual = [a-dot(row,beta) for a,row in zip(y,x)]
    sse = dot(residual,residual)
    total = variance(y,0)*n
    if not math.isfinite(sse) or sse <= 0 or not math.isfinite(total) or total <= 0:
        raise ValueError('A varying response and positive finite residual variance are required.')
    if covariance == 'HC3':
        rows = transpose(q)
        leverage = [dot(row,row) for row in rows]
        if max(leverage) >= 1-1e-10:
            raise ValueError('HC3 is unstable because an observation has leverage near one.')
        factor = [[dot(row,invrow)*error/(1-h) for invrow in inverse]
                  for row,error,h in zip(rows,residual,leverage)]
        # Comprimi una volta: gli SE di curve/probe usano poi p righe, non n.
        # L'ortogonalita' conserva ||factor*c|| senza equazioni normali.
        _,factor = _qr_columns(factor)
    else:
        factor = [[v*math.sqrt(sse/(n-p)) for v in row] for row in transpose(inverse)]
    cov = matmul(transpose(factor),factor)
    if any(not math.isfinite(v) for row in cov for v in row) or any(not math.isfinite(v) for v in beta):
        raise ValueError('The fitted coefficients/covariance are numerically unsupported.')
    return dict(beta=beta, covariance=cov, factor=factor, residual=residual,
                sse=sse, total=total, df=n-p, condition_number=condition)
