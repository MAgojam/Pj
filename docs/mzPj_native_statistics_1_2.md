# Native statistics 1.2.0 in Pj/Pjp

Development update of 28 November 2026. This updates the native library, not a
published Pj release number. The existing 1.8.0 DOCX/PDF manuals describe the
previous 1.1.0 backend; this supplement documents the current addition.

```python
import pj_stats_rust as rust
print(rust.__version__)  # 1.2.0 in the updated test JMO
```

New independent native functionality covers normal/t/chi-square/F distributions,
Fisher/McNemar/Yates/G tests, multiple OLS with HC3/VIF/diagnostics, assumptions
and rank tests, effect sizes and intervals, parallel bootstrap/permutation,
wide-data column t tests, robust descriptives, Tukey-Kramer/Games-Howell and
prospective t/ANOVA power. No NumPy/SciPy statistical runtime is required for
these functions. Graphics in the examples use Pj's existing shared libraries.

The canonical algorithms, Python helpers, source and independent reference
tests are maintained in [pj_stats_rust](https://github.com/MAgojam/pj_stats_rust).
See its [validation notes](https://github.com/MAgojam/pj_stats_rust/blob/main/VALIDATION.md),
[API guide (Italian)](https://github.com/MAgojam/pj_stats_rust/blob/main/API_1_2_IT.md)
and [README](https://github.com/MAgojam/pj_stats_rust/blob/main/README.md).

## Visual and functional test scripts

Use **Scripts → Load**, then Run, in Pj or Pjp. No Service file and no selected
variables are needed for these three self-contained synthetic examples:

| File in pjscript/ | What to check |
|---|---|
| 82_native_inference.py | Version 1.2.0; populated OLS/HC3 and model tables, Shapiro/Brown-Forsythe, rank tests, Fisher and quantiles |
| 83_native_resampling_effects.py | BCa/effect-size CIs, exact/Monte Carlo labels, paired differences, identical fixed-seed estimates across thread counts |
| 84_native_comparisons_power.py | Tukey/Games-Howell, column-local error for the intentionally constant outcome, robust descriptives, integer sample sizes and interactive power curves |

Run each with jamovi Python and System Python. The scripts do not write data or
dataext. Timings describe one run on the current PC, not a performance comparison.
Do not interpret synthetic values as clinical results or benchmarks.

## Interpretation

Raw outputs retain f64 precision. Format only for display. Historical bootstrap
generators and seeds are retained; new parallel routines have separate deterministic
streams. Median CIs use binomial order statistics and may be unbounded for small n.
Rank-effect intervals are asymptotic. Wide-data t confidence intervals are not
adjusted; their p-values are corrected over valid columns only. Tukey/Games-Howell
p-values already refer to the family and do not need another Holm adjustment.

Power is prospective: balanced common-SD independent, one-sample/paired t tests
and fixed-effects one-way ANOVA. Paired effects use SD of differences; n denotes
pairs. There is no automatic clustering, attrition, Welch or mixed-model adjustment.

## macOS compatibility and packaging

External Python processes receive no inherited PYTHONHOME/PYTHONPATH; the parent
R environment is unchanged. Darwin discovery excludes the interpreter inside
jamovi.app when System is requested. A full CPython colorsys fallback is used
only if the standard module is missing, enabling bundled mpmath/SymPy imports.
Windows regression checks and native macOS CI do not establish a real macOS
jamovi desktop or quarantined JMO sideload test; those remain separate.

The compiler installs R source directories directly, so .Rbuildignore alone
does not remove duplicate OMVs. `.github/scripts/finalize-jmo.py` verifies and
removes only byte-identical R-package copies, preserving Data Library originals
and all other member hashes. Local Windows and macOS build scripts call it;
other build entry points must also call it before distribution.

The external-OMV service still uses internal AnalysisOptions ProtoBuf fields.
That existing implementation is isolated in R/mzPj_omv_service.R and must be
disclosed/reviewed for compatibility when Core changes, not treated as public API.
