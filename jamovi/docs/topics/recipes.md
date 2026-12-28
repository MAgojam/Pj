# Short examples

Copy one example into an editor draft, then use the editor's Run command. These examples use invented local values and leave the open dataset unchanged. They work in Pj and Pjp; no Service file is needed. Helpers are already available by name.

## A calculated native table

```python
values = [1, 2, 3, 4]
mzpjShowTable([{"N": len(values), "Mean": sum(values) / len(values)}],
              name="recipe_summary", title="Invented values")
```

Expected: N = 4 and Mean = 2.5. No optional package is needed.

## Markdown text

```python
mzpjShowText("### Example report\nThis text is supplied by the script.",
             name="recipe_text")
```

Expected: a heading and a paragraph in Results. Use `print()` for console output instead.

## The included library catalog

```python
mzpjShowTable(mzpjListLibraries(), name="recipe_catalog",
              title="Available Pj libraries")
```

Expected: library records with version and availability/activation information. The boolean fields depend on the interpreter, platform and libraries already activated.

## Symbolic algebra

```python
sp = mzpjUseLibrary("sympy")
x = sp.symbols("x")
print(sp.expand((x + 1)**2))
```

Expected: `x**2 + 2*x + 1`, using the supplied SymPy copy.

## A native calculation

```python
rust = mzpjUseLibrary("pj_stats_rust")
print(rust.calcola_media([2.0, 4.0, 6.0]))
```

Expected: `4.0` on a supported platform with the matching native package.

## Four supplied points

```python
points = {"x": [1, 2, 3, 4], "y": [2, 3, 3, 5]}
mzpjShowScatter(points, x="x", y="y", name="recipe_scatter",
                title="Invented observations", result_type="html")
```

Expected: an interactive D3 scatter plot with four points, without a fitted model or additional scientific plotting package.

For real data, follow [data and missing values](data.md), then adapt a documented example to exact selected column names. Dataset-only OMV writing and new Output columns deliberately change files or data and are separate workflows.

[Editor](editor.md) · [Results](results.md) · [Graphics](graphics.md) · [Libraries](libraries.md) · [All help](../index.md)
