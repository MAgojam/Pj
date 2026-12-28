# Pj Editor plus

## Overview

Pjp adds explicit variable selection to the [Pj Editor](pj.md). It shares the same execution engine, Settings, result helpers and libraries.

## When to use it

Choose Pjp when the script should receive a defined set of variables, particularly when teaching a workflow or adapting an analysis to a different dataset. Selecting a variable makes it available; it does not assign a statistical model or automatically convert it to numeric data.

## Get started

1. Assign the needed columns to Variables.
2. Check their exact names and measurement roles.
3. Use `print(list(data))` to confirm which columns the script can access.
4. Enter or load the script, choose the interpreter and use the editor's Run command.

For example, after selecting a numeric variable called `score`:

```python
import math
values = [v for v in data["score"]
          if isinstance(v, (int, float)) and not isinstance(v, bool)
          and math.isfinite(v)]
mzpjShowTable([{"N": len(values),
                "Mean": sum(values) / len(values) if values else None}],
              name="selected_summary", title="Selected score")
```

N counts finite numeric values; a completely missing selection produces an undefined mean, not zero. Replace `score` with the exact selected column name. A script using only invented local values can also run without selected columns.

## Data and outputs

`data` contains the selected input columns. Missing values normally become `None`; categorical values are represented by their labels. Preserve the alignment of rows when combining variables. Creating a new `data` entry can return an output column; it is not a request to overwrite an input column.

Use [data and output guidance](topics/data.md) before returning new dataset columns. Subsetting a list for a descriptive calculation is different from shortening a column returned to the dataset.

## Shared options and help

[Editor and Settings](topics/editor.md) · [Results](topics/results.md) · [Graphics](topics/graphics.md) · [Libraries](topics/libraries.md) · [Native statistics](topics/statistics.md) · [Examples](topics/recipes.md) · [Troubleshooting](topics/troubleshooting.md)

Selecting an interpreter does not install its optional packages. Browse Help without replacing a working editor draft; copy an example only when you intend to use it.

[All Pj help](index.md)
