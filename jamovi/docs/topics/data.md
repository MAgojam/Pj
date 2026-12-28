# Data and output columns

## The current dataset

`data` is a dictionary: keys are exact column names and values are lists. Pj normally provides input columns automatically; Pjp provides the selected columns. Missing values normally become `None`; category labels are not automatically numeric codes.

```python
print(list(data))
```

When using paired variables, construct complete pairs together. Filtering each column separately can match observations from different rows. Record the included N and how missing or non-finite values were handled.

## Native sorting, search and filters

jamovi 29 provides dataset sorting and search. A displayed row position is not a stable study or participant identifier. Search matches are not the analysis sample size and search is not a statistical filter. Keep an identifier when inspecting results after sorting or editing, and use the appropriate jamovi filters to define inclusion.

## Returning new columns

Both editors support native dataset outputs. A new `data["new_name"]` entry can produce a calculated column through the editor's output mechanism. Preserve the input row alignment and represent missing results with `None`. Do not reuse the name of an input column to request overwriting it.

Returning the same new names updates those outputs. Omitting an existing output in a successful execution can remove that analysis's output column. These values are not persistent jamovi Compute/Transform formulas. Save the document before trying an example that creates columns.

## External data

`dataext` starts empty and remains separate from the open dataset. Settings → External OMV files → Read loads an external dataset; Save writes the last successful external dataset. The optional preview shows ten rows and all columns without executing Python. Reading or saving `dataext` does not replace the current `data` or use its Output columns.

`mzpjReadOmv(path)` and `mzpjWriteOmv(...)` support explicit dataset-only OMV files. Writing such a file does not save the current editor analysis or its Results. Paths must refer to the intended file; consult the complete function manual before enabling overwrite.

[Editor](editor.md) · [Examples](recipes.md) · [Troubleshooting](troubleshooting.md) · [All help](../index.md)
