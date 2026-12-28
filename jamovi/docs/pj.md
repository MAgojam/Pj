# Pj Editor

## Overview

Use Pj to analyse the current dataset with Python and present text, tables and graphics in Results. Use [Pj Editor plus](pjp.md) when you prefer to select the available variables explicitly.

## When to use it

Pj is suitable for a reusable script, a small calculation, teaching examples or a report using several dataset columns. Examples built from local Python values can run without a dataset.

## Get started

1. Choose jamovi Python or System Python in Settings. Check Python info for the environment actually in use.
2. Inspect the available columns with `print(list(data))`.
3. Enter or load Python code, then use Run in the editor.
4. Read console messages and structured Results. Save the jamovi document to preserve the analysis and editor state.

```python
values = [1, 2, 3, 4]
mzpjShowTable([{"N": len(values), "Mean": sum(values) / len(values)}],
              name="first_summary", title="Example summary")
```

This example needs no optional library and produces N = 4 and Mean = 2.5. It does not change the dataset. Pj's `mzpj...` helpers are already available in the editor; do not import them from an invented package.

## Data and execution

`data` is a dictionary of column lists, not an automatic pandas DataFrame. Pj normally supplies the dataset's input columns; an optional first-line column restriction is described in the full manual. The analysis's own output columns are excluded from its automatic input list. Missing values normally become `None`.

Typing or loading an editor draft is distinct from applying it with Run. Saving a script, browsing Help and changing a figure's display size are not commands to run new Python code. A new Python process is used for each Run: variables created in one execution are not an interactive session for the next.

## Options and further help

[Editor and Settings](topics/editor.md) · [Data and outputs](topics/data.md) · [Results](topics/results.md) · [Graphics](topics/graphics.md) · [Libraries](topics/libraries.md) · [Examples](topics/recipes.md) · [Troubleshooting](topics/troubleshooting.md)

Scripts run with the selected interpreter's permissions. Read unfamiliar code before running it. Optional packages must exist in the selected environment.

[All Pj help](index.md)
