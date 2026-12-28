# Graphics and export

## Choose the helper and result type

General D3 helpers cover scatter, histogram, box plot, bar, line, intervals, distributions, correlation and paired-profile displays. They can draw supplied data without installing a scientific Python plotting library. Statistical preparation may have additional requirements.

| Result type | Intended use | Check before export |
|---|---|---|
| `html` | Interactive display in Results | The target document format may not preserve interactions |
| `svg` | Native vector figure | Check labels, clipping and the exported document |
| `image` | Native raster figure | Browser capture must finish before saving/exporting |

Use `result_type` where the helper supports it. The older `static=True` option on Chart.js/Plotly supplies a static export figure; it is not a request to preserve interactive controls in Word or PDF. Browser-generated images require the editor's capture integration; a consumer using the service API has separate responsibilities.

## Small D3 example

```python
points = {"x": [1, 2, 3, 4], "y": [2, 3, 3, 5]}
mzpjShowScatter(points, x="x", y="y", name="example_scatter",
                title="Invented observations", result_type="html")
```

This shows four points. It does not fit a regression or test an association. Missing/non-finite coordinates and missing groups are excluded together by the helper.

## Dimensions

Explicit width/height on an individual helper take precedence over Settings. Omitted dimensions follow the editor defaults. Figure-size zoom changes display size; it is different from a data-axis zoom or a statistical calculation. Check the figure at the intended export size.

## Libraries and specialised displays

`mzpjShowChart()` uses Chart.js configurations. `mzpjShowPlotly()` and the guided Plotly helpers support offline Plotly output. Matplotlib/pandas examples need those packages in the selected interpreter; Pj does not include them in its library bundle.

Interaction plots and the Barber–Johnson helper have specific data contracts. Their presence does not make arbitrary inputs appropriate for those analyses. Follow their documented examples and verify assumptions.

[Libraries](libraries.md) · [Examples](recipes.md) · [Troubleshooting](troubleshooting.md) · [All help](../index.md)
