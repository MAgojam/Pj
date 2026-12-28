# Troubleshooting

## A name or column is missing

Check `print(list(data))`, exact spelling and Pjp's Variables list. `data` is a dictionary, not a pandas DataFrame. Missing values are normally `None`; do not pass them to a function that requires finite numbers.

Pj helpers such as `mzpjShowTable` are already provided by the editor. They are not functions to import from a package called `mzpj`.

## A package cannot be imported

Open Python info and confirm the selected interpreter. For an included library use `mzpjUseLibrary()` before importing it. Selecting System Python does not install pandas, SciPy or Matplotlib. A bundled/system source conflict requires choosing the source before import and running again.

Native statistics additionally require a supported 64-bit CPython platform and the matching binary. Report the interpreter, platform, Pj version and library version when seeking help.

## Old code or unexpected results

Check the editor draft and the last code applied with Run. Loading a script or saving a draft is not execution. A Service file executes before the editor code, so inspect it as well. Error messages identify the originating source and line when available.

## A graphic is missing or export differs

Wait for any native-image capture to finish. Check [graphics and export](graphics.md), result type, dimensions and the destination format. A working interactive HTML display does not certify Word, PDF or LaTeX export. Large output may exceed the aggregate transmission budget; reduce unnecessary content.

## External data or output columns are unexpected

`dataext` is separate from `data`. Saving an external dataset does not save the current analysis. A successful run can update or remove output columns according to which new names are returned. Preserve row alignment and do not request input-column overwrites.

## Help shows another page

Following a topic link pauses following the selected analysis. Use the breadcrumb or re-enable Follow. Shared pages and analysis guides use the same native Help panel; they do not execute Python snippets. The native “Run Pj Editor” control creates an analysis, whereas the editor's Run executes its script.

[Pj](../pj.md) · [Pjp](../pjp.md) · [All help](../index.md)
