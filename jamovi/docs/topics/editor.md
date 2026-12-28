# Editor and Python environment

## Code and Run

The editor holds a draft; Run applies and executes its code. Scripts → Load reads a UTF-8 Python file into the editor; loading alone does not run that file. Scripts → Save saves the editor text. Save the jamovi document separately to preserve its analysis, data and Results.

Each Run starts a fresh Python process. Put reusable definitions in the script or in a Service file rather than relying on variables left by an earlier execution.

## Interpreters

| Choice | Python used | Optional packages |
|---|---|---|
| jamovi Python / Embedded | Included in the running jamovi installation | Only packages supplied by that environment, plus Pj's included libraries |
| System Python | A separately installed interpreter | Packages installed for that interpreter, plus Pj's included libraries |

Use Python info in Settings to inspect the actual interpreter and available libraries. Changing the interpreter is distinct from choosing `source="bundled"` or `source="system"` for a library. Pj does not silently install missing packages.

## Service files

Service loads a Python file whose definitions execute before the editor code in the same execution environment. Its text is separate from the editor draft. Use it for functions you want to reuse; keep the file available when you need to reload or change it. An error message distinguishes the service source from the editor source.

## Results and figure settings

Console output modes control the displayed code or interpreter information. Figure width and height in Settings supply defaults; explicit dimensions on an individual helper take precedence. These settings are described in [graphics](graphics.md).

Read, Save and preview for external OMV data are a separate workflow; see [data](data.md). Browsing Help or saving an editor file does not run a new script. Interrupt a long calculation before editing and running a replacement.

[Pj](../pj.md) · [Pjp](../pjp.md) · [All help](../index.md)
