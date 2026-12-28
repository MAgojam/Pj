# Included libraries

Pj 1.9.1 supplies twelve Python libraries and the separate pj_stats_rust 1.2.0 native backend. The library source is independent of the interpreter choice: a supplied library can be used with either Embedded or System Python.

## Inspect availability

```python
mzpjShowTable(mzpjListLibraries(), name="library_catalog",
              title="Pj library catalog")
```

The catalog reports versions, availability and activation. Availability depends on the environment and supported platform; an installed System package is not automatically Pj's bundled copy.

| Library | Typical use |
|---|---|
| SymPy | Symbolic expressions and algebra |
| mpmath | Arbitrary-precision numerical calculations |
| Jinja2, MarkupSafe | Templates and text escaping |
| tabulate | Textual tables |
| uncertainties | Propagation of numerical uncertainties |
| SimPy | Discrete-event simulation |
| more-itertools | Iteration utilities |
| Plotly | Plotly objects for interactive graphics |
| narwhals, packaging | Supporting data/version utilities |
| pj_numeric | Portable numeric helpers, probability tails and OLS/HC3; uses bundled mpmath |
| pj_stats_rust | Native statistical functions; see the statistics guide |

## Activate before importing

```python
sp = mzpjUseLibrary("sympy")
x = sp.symbols("x")
print(sp.expand((x + 1)**2))
```

The expected expression is `x**2 + 2*x + 1`. The default `source="bundled"` uses the supplied copy. `source="system"` uses the selected interpreter's normal import environment; it does not switch interpreters or install a package.

Select the source before importing. If a library was already imported from another source, Pj reports the conflict instead of replacing that loaded module. Correct the order/source and Run again.

The supplied libraries require Python 3.10 or newer. The native backend additionally needs a supported 64-bit CPython platform. NumPy, SciPy, pandas and Matplotlib are not included in this library bundle; only examples that require them need a suitably equipped environment.

The embedded interpreter's package set depends on the jamovi distribution; its Python version alone does not guarantee NumPy or SciPy. Check Settings → Output → Show Python info. If a documented example requires an unavailable package, choose a System Python where that package is installed. Pj does not install packages into jamovi's embedded interpreter.

## Portable numeric calculations

```python
numeric = mzpjUseLibrary("pj_numeric")
print(numeric.mean([1, 2, 3, 4]))
print(numeric.student_ppf(0.975, 10))
```

Expected: `2.5` and approximately `2.228138852`. This focused Pj library accepts Python lists and scalars. It provides the operations needed by Pj's data, effect-size and interaction helpers without NumPy/SciPy. It does not implement ndarray, replace those packages or change the meaning of `import numpy` or `import scipy`. Scripts explicitly importing external packages still need them.

[Native statistics](statistics.md) · [Examples](recipes.md) · [Troubleshooting](troubleshooting.md) · [All help](../index.md)
