# Pj 1.9.0

Requires jamovi 28.18.0 or later. The public Python service remains API 1.

## Native statistics

Pj now bundles pj_stats_rust 1.2.0: 73 exported native functions, including 47
additions for distributions and tails, exact contingency tests, multiple OLS
with HC3/VIF/diagnostics, assumption and rank tests, effect sizes with intervals,
deterministic parallel resampling, wide-data t tests, robust descriptives,
Tukey–Kramer/Games–Howell and prospective balanced t/ANOVA power planning.
Raw numeric outputs retain floating-point precision. Historical bootstrap
generators and their seed streams are preserved.

The corresponding Rust source, Python helpers and independent tests are public
in [pj_stats_rust](https://github.com/MAgojam/pj_stats_rust), at commit
`978513b5abb2af70390365e5cc29a8968b30c41d`. Pj packages the verified native
binaries for Windows x64, Linux x64, macOS Intel and Apple Silicon.

## Compatibility and packaging

External System Python receives no inherited PYTHONHOME/PYTHONPATH from jamovi;
the parent R environment is unchanged. macOS discovery excludes jamovi's bundled
interpreter when System is selected. A full CPython colorsys fallback is used
only when the standard module is absent, allowing bundled mpmath/SymPy imports.
The fallback retains its PSF licence and provenance.

The JMO finalizer removes only verified byte-identical OMV copies inside the R
package. All five Data Library originals are retained. Ribbon icon metadata is
included for jamovi versions supporting module menuIcons.

## Examples and manuals

Load scripts 82–84 from pjscript in either editor and use either interpreter:

- 82_native_inference.py: models, assumptions, rank and contingency inference.
- 83_native_resampling_effects.py: resampling, effect intervals and reproducibility.
- 84_native_comparisons_power.py: multiple comparisons, column tests, robust
  descriptives and interactive prospective power curves.

These synthetic examples require no Service file or selected dataset columns.
The IT/EN library manuals include the new methods, limits, examples and all
native signatures, in Markdown, DOCX and PDF.

## Validation and limits

Native 1.2.0 passes 30 Rust unit tests and 90 Python tests on all four targets,
with independent R/SciPy numerical references. Pj backend checks exercise both
Python modes on all four targets. Windows and WSL2 desktop visual tests passed
with both interpreters. Backend CI does not establish a macOS desktop or
quarantined-download sideload test; those remain separate checks.

Affected Linux jamovi runtimes still have an unresponsive native resize handle;
use per-function width/height or Settings. The external-OMV adapter still uses
internal AnalysisOptions ProtoBuf fields and requires review when Core changes.
Cross-result graphics linking remains a future API addition.
