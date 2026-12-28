# pj_numeric — portable numerical tools

Pj 1.9.1 candidate; library 0.1.0, GPL-2.0-or-later. Available in both editors
and the shared Python service. The native Rust backend and service API1 remain
unchanged. This is a focused library for Pj's calculations, not a replacement
for the NumPy/SciPy APIs or an ndarray implementation.

```python
numeric = mzpjUseLibrary('pj_numeric')
print(numeric.mean([1, 2, 3, 4]))              # 2.5
print(numeric.student_ppf(.975, 10))           # approximately 2.228138852
print(numeric.rankdata([3, 1, 1]))             # [3.0, 1.5, 1.5]
```

The source and license accompany Pj. It is included in the checksum-verified
pure-Python archive with mpmath 1.3.0. No downloads or pip installation occur.
Activation follows the existing bundled/system source rules. Select bundled
libraries before importing another copy of their dependencies. Python 3.10+
is required. The catalog contains twelve Python libraries plus pj_stats_rust.

## Public functions

| Function | Contract |
|---|---|
| `numeric(values)` | Copy a numeric sequence; None becomes NaN. Reject text, booleans and infinity. |
| `mean(values)`, `variance(values, ddof=1)`, `stdev(values, ddof=1)` | Finite numeric inputs; variance/SD return NaN with insufficient observations. |
| `quantile(values, probability)` | Nonempty sample; linear interpolation, type 7; probability in [0,1]. |
| `rankdata(values, method='average')` | Finite sample; average, min, max, dense or ordinal; stable ordinal ties. |
| `median_abs_deviation(values, scale=1)` | Median absolute deviation divided by scale; `'normal'` uses the normal 0.75 quantile. |
| `normal_ppf(p)`, `normal_sf(x)` | Standard normal quantile and upper-tail probability. |
| `student_ppf(p, df)`, `student_sf(x, df)` | Student t quantile and upper tail; positive finite df. |
| `chi2_sf(x, df)`, `f_sf(x, dfn, dfd)` | Chi-squared and F upper tails; positive finite degrees of freedom. |
| `hedges_correction(df)` | Exact gamma-ratio J(df), df > 1. |
| `linspace(start, stop, count)` | Inclusive endpoints, integer count >= 2. |
| `dot(left, right)`, `transpose(matrix)`, `matmul(left, right)` | Plain-list vector/matrix operations; matching rectangular dimensions required. |
| `ols(design, response, covariance='OLS')` | Finite independent rows, rectangular design, n > p; OLS or HC3. Returns beta, covariance, SE factor, residual, SSE, df and condition number. |

Remove missing values explicitly before reductions, ranking or matrix fitting.
The higher-level `mzpj*` helpers retain their existing missing-value rules and
row alignment. No input is mutated. Returned objects are lists, floats and
dictionaries, not NumPy arrays. Quantile endpoints 0 and 1 map to infinities
for the unbounded probability distributions. Computations return binary64
floats; values outside that range are not arbitrary-precision results.

## Statistical and numerical conventions

`mzpjRowStatistic`, `mzpjStandardize`, `mzpjRank`, `mzpjEffectSize`,
`mzpjSamplingVariance`, `mzpjEffectInterval`, `mzpjMetaWeights` and
`mzpjShowInteraction` use this bundled engine. Their public signatures and
statistical definitions are preserved. Effect-size formulas still follow the
documented metafor references; no pooled meta-analysis is introduced.

Normal quantiles use Python's NormalDist. Student/F tails use the regularized
incomplete beta function, chi-squared tails use the regularized upper incomplete
gamma function, and Hedges J uses log-gamma differences. mpmath runs in a private
35-digit context before conversion to float; it does not change user precision.
Student quantiles use bracketed upper-tail inversion.
When Pj's catalog confirms an available pj_stats_rust backend, the shared
helpers reuse its t/chi-squared/F tails and t quantiles. The native binary is
loaded only when those functions are needed. Without that native backend,
the mpmath path remains available; this library does not add a compiled dependency.

OLS uses reduced modified Gram–Schmidt QR with two-pass reorthogonalization.
The condition number comes from the singular values of the small R matrix;
rank-deficient or excessively ill-conditioned designs are rejected. There is
no n-by-n Q matrix and no normal-equation inversion. HC3 checks leverage near
one; its SE factor is compressed once by QR before computing curves. The
interaction retains t inference for OLS and asymptotic normal inference for
HC3, pointwise intervals and the existing Johnson–Neyman calculation.

## Limits and existing examples

`import numpy` and `import scipy` retain their normal meanings and availability.
No replacement package is registered under those names. This library does not
provide pandas, matplotlib, statsmodels, arbitrary tensor operations, sparse
matrices, optimization or the complete scipy.stats catalog. The older BCG REML,
NumPy regression, paired-test and MANOVA examples retain their explicit external
requirements. Choose an appropriately equipped System Python for those scripts.
New script [85_portable_numeric.py](../pjscript/85_portable_numeric.py) is
self-contained. Examples 64, 65 and 79 use the portable higher-level helpers.

Numerical references: [Python statistics](https://docs.python.org/3/library/statistics.html),
[mpmath special functions](https://mpmath.org/doc/current/functions/gamma.html),
and [mpmath matrices/SVD](https://mpmath.org/doc/current/matrices.html).
Reference tests against SciPy, statsmodels and the existing metafor fixtures
are separate from execution with NumPy/SciPy imports blocked. Desktop and macOS
acceptance remain separate from Windows backend tests.
