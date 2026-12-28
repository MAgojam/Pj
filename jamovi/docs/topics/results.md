# Text and tables in Results

Pj helpers are available directly in the editor namespace. Use stable, distinct `name` values for results you want to identify across runs.

## Text

`print()` writes to console output. `mzpjShowText(content, name=None)` adds Markdown text to Results. Put a heading inside the Markdown when needed; this function has no `title` argument.

```python
mzpjShowText("### Example report\nFour invented observations.", name="report")
```

## Native tables

`mzpjShowTable()` accepts records, column dictionaries or rectangular rows. The default `render="native"` creates a jamovi table, suitable for standard result formatting and document export.

```python
mzpjShowTable([{"Measure": "Example", "N": 4, "Mean": 2.5}],
              name="summary", title="Descriptive summary")
```

The numbers above are supplied illustrative values; the helper displays them and does not fit a statistical model. Calculate your statistics before passing them to a table. Use `None` for undefined values and explain exclusions in notes.

## HTML tables

Choose `render="html"` for cell colours, zebra stripes, scrolling or an accordion. These presentation options are not interchangeable with native-table properties. A scrollable HTML display is different from a publication table; verify the exported result in the document format you need.

Grouped headers, footnotes, p-value formats and significance symbols are available for the supported table mode. Read the full handbook for their argument contracts instead of supplying HTML options to native mode.

## Other result types

`mzpjShowHtml()` presents HTML. `mzpjShowImage()` presents supplied image content. D3, Chart.js and Plotly helpers offer additional choices described in [graphics](graphics.md). Large or numerous results are subject to an aggregate transmission budget; summarise unnecessary output rather than removing the protection.

[Examples](recipes.md) · [Troubleshooting](troubleshooting.md) · [All help](../index.md)
