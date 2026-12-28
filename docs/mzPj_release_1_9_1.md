# Pj 1.9.1 — development candidate for jamovi 29

This candidate adds native Help for Pj Editor and Pj Editor plus, with shared
guides and short runnable examples. Windows desktop acceptance is PASSED for
Pj/Pjp with Embedded and System, including pj_numeric and interaction spacing.
It has not been released; macOS CI and desktop acceptance remain pending.
Pj/Pjp is awaiting assessment for
inclusion in the official jamovi module library.

## Help

The jamovi 29 Help panel follows the selected editor. Eleven offline Markdown
pages cover the two editors, execution, data/outputs, results, graphics,
included libraries, native statistics, examples and troubleshooting. Examples
run only when copied into the editor and executed with Run.

## Build compatibility

The candidate declares **minApp 29.0.0**. jmvtools 29 builds the UI as ES
modules for jamovi 29, so this package must not claim compatibility with the
legacy jamovi 28 loader. UI version metadata is readable by esbuild and the
earlier Browserify workflow. The macOS CI configuration targets jamovi 29.0.1.0
and verifies the two CDN installer checksums.

CI pins Node 24.24.0, checks version metadata before building and covers changes
to all UI/Help sources. Scientific-package availability is recorded separately
for each interpreter: absent optional embedded packages do not suppress basic
tests or Rust examples; a broken installed package fails the check. The isolated
System Python must provide NumPy/SciPy for the scientific tests. macOS runner
execution remains pending.

The Python service API remains **1** and the native statistics backend remains
**pj_stats_rust 1.2.0** with 73 functions. The candidate adds **pj_numeric 0.1.0**
as the twelfth pure-Python library, using the existing mpmath dependency.
Data preparation, effect-size helpers and OLS/HC3 interaction no longer need
NumPy/SciPy. Their statistical definitions, signatures and result schemas are
preserved; the numerical implementation now uses lists, standard-library
statistics and reduced QR with reorthogonalization. Reference comparisons are
kept separate from portable runtime checks. Editor layout is unchanged.
Explicit NumPy/SciPy/pandas/statsmodels examples retain their requirements.
See the [numeric library](mzPj_numeric.md) and self-contained script 85.

The published Pj 1.9.0 release and its earlier requirements remain separate.
[Native Help](../jamovi/docs/index.md) · [Italian notes](mzPj_release_1_9_1_it.md)
