# Native statistical functions

Pj 1.9.0 supplies pj_stats_rust 1.2.0, with 73 exported functions. They run in a supported 64-bit CPython interpreter without NumPy/SciPy. This backend is distinct from Pj's R service API, which remains version 1.

In Pj 1.9.1, `mzpjRowStatistic`, `mzpjStandardize`, `mzpjRank`, `mzpjEffectSize`, `mzpjEffectInterval`, `mzpjSamplingVariance`, `mzpjMetaWeights` and `mzpjShowInteraction` use the supplied pj_numeric library. These helpers no longer require NumPy/SciPy. The Rust backend remains separate and unchanged. Scripts with explicit external imports retain their own requirements; check [library availability](libraries.md).

## Start with a simple calculation

```python
rust = mzpjUseLibrary("pj_stats_rust")
print(rust.__version__)
print(rust.calcola_media([2.0, 4.0, 6.0]))
```

With the matching package, the version is `1.2.0` and the mean is `4.0`. Use finite numeric inputs. A successful mean calculation does not validate the assumptions of a later statistical model.

## Function families

| Family | Examples and decisions |
|---|---|
| Descriptives and distributions | Means, quantiles, robust summaries, CDFs and quantiles; define missing-value handling |
| Associations and ranks | Pearson/Spearman/Kendall, Mann–Whitney, Kruskal–Wallis; preserve pairing and independence |
| Contingency tables | Fisher, chi-square, McNemar; distinguish independent and paired observations |
| Linear models | Multiple regression, ANOVA/ANCOVA, HC3 and diagnostics; specify outcomes, factors and covariates |
| Repeated measures | RM-ANOVA, RM-ANCOVA, RM-MANOVA and RM-MANCOVA; preserve subject-level structure |
| Resampling and effects | Bootstrap, permutations and effect intervals; report seed, method and exact/Monte Carlo status |
| Multiple comparisons and power | Adjustments, Tukey/Games–Howell and balanced t/ANOVA planning; use the appropriate design |

The complete API gives signatures, returned fields, assumptions and error conditions. Function names are public API identifiers: retain their exact spelling, including the Italian names.

## Existing guided examples

Repository scripts 82–84 cover inference, resampling/effect sizes, comparisons and power. These are separate `.py` examples, not additional Data Library analyses. Scripts 71–73 cover earlier native and repeated-measures workflows. Check each script's requirements and use Scripts → Load, then Run.

[Complete native API](https://github.com/MAgojam/pj_stats_rust/blob/main/API_1_2_IT.md) · [Pj examples](https://github.com/MAgojam/Pj/tree/main/pjscript)

[Libraries](libraries.md) · [Examples](recipes.md) · [All help](../index.md)
