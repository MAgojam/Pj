# Use Python in another jamovi module through Pj

Current reference: Pj **1.9.0**, public service **API 1**, jamovi **28.18.0+**.
The versioned sections below identify when features were introduced; they do not
refer to an unreleased candidate. MetaPj is a separate consumer example, not a Pj dependency.

## Try the API directly from Rj

Three R examples in [rjusepj](../rjusepj/README.md) separate library/calculation
checks from native Tables and Python-generated Chart.js, D3 and Plotly graphics.
See the [Italian guide](mzPj_rj_api_it.md). Use jamovi R in distributed Rj/Rj+;
examples 01/02 use default Embedded, while 03 explicitly requests System Python
with pandas/Matplotlib already available. NumPy is also present in jamovi Embedded. Since Pj 1.6.0, the module
includes a shared Rj-specific adapter using its existing Results root. This adapter does not require a change to Rj. Other modules retain their own .b.R/.r.yaml mapping.
Browser-generated Image capture for D3/Chart.js/Plotly is specific to Pj/Pjp;
service callers can supply ready PNG bytes through mzpjShowImage instead.

## External data and dataset transformations

Since Pj 1.6.0 the module exposes sorting, column order/combination, wide/long and
validated merge helpers. See the [dataext guide](mzPj_dataext.md).
API1 scripts receive an initially empty `dataext`. If populated, an optional
`omv_export` response contains `filename`, base64 `content`, dimensions and a
compact `preview` (first ten rows). No Prepare or Save call is required. The
compressed archive is limited to 32 MiB. Check capabilities `dataext`,
`dataset_reshape`, `omv_dataset_io`, `omv_export` before using these features.
The calling module owns saving, any file dialog and state between API calls.
Do not put the archive record into native Results/state. It is validated
separately and excluded from the engine Results size measurement. No editor or
save dialog is opened by an API call. Explicit `mzpjWriteOmv(path, ...)`, Output,
all existing result types, cancellation and timeout contracts remain available.
API1 stays version 1.

## OMV helpers since Pj 1.6.0

Python code passed to `mzPjRunPython()` can call `mzpjReadOmv()` and
`mzpjWriteOmv()` directly, without a Service script. See the
[OMV guide](mzPj_omv.md) for signatures, dataset-only scope, metadata and paths.
These helpers are not part of published 1.5.0 packages: check the module version
before relying on them. API1, checkpoints, timeouts and result mapping remain
unchanged. Files are accessed by the selected interpreter; the calling module
must choose accessible paths and handle errors. Writing an OMV neither changes
the current jamovi dataset nor creates results in the caller.

> **Historical compatibility advisory — jamovi 28.17.** Current Pj requires jamovi
> 28.18.0 or later, whose native Svg document-save fix supersedes this blocker.
> On the earlier jamovi 28.17.0.0,
> native Svg results can prevent saving the `.omv` document
> (`DataSetModel.instance_path` error), reproduced on Windows and Linux.
> This affects D3 `result_type='svg'`, Chart.js/Plotly `static=True`, and service
> hosts creating native Svg results. See the [compatibility advisory](mzPj_jamovi_svg_compatibility.md)
> and [upstream issue #1907](https://github.com/jamovi/jamovi/issues/1907).
> The separate LaTeX export report is [#1902](https://github.com/jamovi/jamovi/issues/1902).
> This advisory updates documentation only; no public API or rendering defaults change.

Public service API **version 1**, introduced
in **Pj 1.3.0**. Earlier public Pj releases do not provide this API. Local service
preview packages used during development are not the public compatibility target.

Pj can execute trusted Python code on behalf of another jamovi module. The host
keeps its R6 analysis, options, selected data and native results; Pj supplies
interpreter discovery, its Python helpers/resources and a structured response.
No Pj editor analysis is created. Each call starts a separate Python process:
there is no persistent session, reticulate or direct sharing of R/Python objects.

Pj 1.4.0 also supplies Plotly through `mzpjUseLibrary('plotly')`
and `mzpjShowPlotly()`. The latter returns portable, compressed offline HTML
for the service API; existing Html `setContent()` mapping remains usable.
See the [Plotly guide](mzPj_plotly.md) for size and browser requirements.
Its optional `static=True` returns a `Svg` item: hosts must map that type
to native `jmvcore::Svg` for document export rather than treating it as Html.
Since Pj 1.5.0, Python runs in a separate process started with `processx`,
a package shipped with jamovi. This includes System Python reached from
Linux jamovi Flatpak through `flatpak-spawn --host --watch-bus`.
The runner change does not alter API version 1.

## 1. Installation and optional dependency

Pj 1.4.0 also exposes `mzpjRowStatistic`, `mzpjRecode`,
`mzpjStandardize` and `mzpjRank` through this same service. They return values
without modifying inputs. See [data preparation](mzPj_data_preparation.md).
`return_columns` remains opt-in; the host still owns Output synchronization.

Pj 1.4.0 additionally exposes `mzpjEffectSize`, `mzpjEffectInterval`,
`mzpjSamplingVariance` and `mzpjMetaWeights` through the same runner, without
changing API version 1 or its call arguments. See the
[meta-analysis helper guide](mzPj_meta_analysis.md) and the
[function handbook](mzPj_python_functions.md). The calling module must pass the
selected study summaries or existing effects/variances and interpret their
scale; Pj does not detect the host's model or fit a pooled model implicitly.
An optional host feature using these helpers needs Pj 1.4.0 or newer;
Pj 1.3.x supplies the original service API, not these helpers.

The user must install **Pj 1.3.0 or newer** for their platform beside your module.
Do not bundle another copy of Pj. An ordinary R `Imports: Pj` is not a replacement
for installing the jamovi module, and may make your module fail to load when Pj
is absent. For an optional Python feature, detect Pj at run time and explain how
to install/update it. Keep your R-only analyses available.

The installed module layout typically contains `<module>/R/<package>`. Pj may
therefore be in a sibling library rather than in `.libPaths()`. The supplied
[connector example](examples/mzPj_connect.R) searches the current libraries,
sibling Pj libraries and `JAMOVI_MODULES_PATH`, then loads only the Pj namespace
and checks the exported API and module version. It does not change `.libPaths()`.
This is an example for jamovi's module layout, not a general R dependency manager.
Test it in your deployed environments. After replacing Pj, restart jamovi so an
already loaded older namespace is not reused.

Check compatibility before running code:

```r
service <- mzPjConnect()  # Copy examples/mzPj_connect.R into your module's R/.
info <- service$info
stopifnot(info$api_version == 1L)
```

`mzPjServiceInfo()` returns `api_version`, `module_version`, `execution`,
`experimental` (FALSE for this public API) and supported `result_types`.
Since 1.5.0 it also returns `capabilities`: `checkpoint=TRUE`,
`flatpak_host_checkpoint=TRUE`, and `timeout_scope='call'`. These are additive
metadata fields; callers using API version 1 must tolerate additional fields.
The connector's `can_cancel` also checks the runner's function arguments, so
it remains usable with Pj 1.3/1.4. Its compatibility wrapper omits `checkpoint`
on those older versions; it does not make older runners cancellable. Require
Pj >= 1.5.0 explicitly when cancellation or a shared timeout is essential.

Pj 1.4.0 exposes `mzpjShowChart` through this same
runner, including the optional floating legend and `static=True`. The default
interactive call returns Html; static mode returns Svg, which a host must map
to `jmvcore::Svg` and `setContent()`. Check `result_types` and handle each type
explicitly; installing a preview does not add that mapping to an existing host.
These additions do not change `mzPjRunPython` arguments or require an editor.
They are not present in the released 1.3.0 packages.

The D3 helpers in Pj 1.4.0 also accept `result_type='svg'`.
This returns a native vector figure while retaining Results interactions;
the host must supply the Svg result mapping described above. The default
`result_type='html'` remains compatible with existing host mappings.
Use the API version for the response contract and the module version for a
minimum feature requirement. Future compatible additions may add fields: do not
require an exact list of metadata names. A future incompatible contract will
require a different API version; this example deliberately rejects other versions.

## 2. Smallest call

Once the Pj namespace is available:

```r
response <- service$run(
    code = "mzpjShowTable([{'N': len(data['x'])}], name='summary')",
    data = data.frame(x = 1:5),
    python = 'jamovi'
)
response$items
response$service
```

You may also call `Pj::mzPjRunPython()` after discovery. Avoid calling that at
package-load time: a missing optional Pj installation should produce a useful
analysis message rather than prevent your entire module from loading.

## Python selection belongs to each API call

`Pj::mzPjRunPython(code=...)` defaults to `python='jamovi'` (Embedded).
To request System Python, pass `python='system'` explicitly. The API does not
read or change the Python selector of an open Pj/Pjp editor analysis. A System
call does not change the default of later calls. A missing selected interpreter
is reported as an interpreter error; the caller should not silently switch it.

```r
embedded <- Pj::mzPjRunPython(code = "print('Embedded Python')")
system <- Pj::mzPjRunPython(code = "print('System Python')", python = 'system')
# In a calling module with its own python option:
response <- service$run(code = pythonCode, data = self$data,
                        python = self$options$python)
```

A caller that always uses Embedded needs no interpreter selector. A caller
that offers both must declare its own List option with values `jamovi` and
`system`, default `jamovi`, and pass that value to the API. Include the option
in rendering/cache keys. MetaPj already does this in its presentation and
extension calls; its UI has a Python interpreter ComboBox.

The editor's internal options use **`bundled` / `external`**; these are not the
API argument names. The API accepts **`jamovi` / `system`**. Rj's **jamovi R /
System R** selection is a separate R-host choice. The Rj examples keep
jamovi R: 01/02 use the default Embedded interpreter, and 03 explicitly selects
System Python. Bundled/system Python
library source selection (`mzpjUseLibrary`) is also separate from the choice
of interpreter.

Windows verification: default Embedded -> explicit System -> default Embedded
again, with matching executable paths on the first/last calls, PASSED
(`Pj_builds/rj_api_20261117/PYTHON_SELECTION.log`, 17 November 2026).

## 3. Parameters and execution

| Parameter | Meaning |
|---|---|
| `code` | One non-missing Python source string. |
| `data` | R data frame, default empty; unique, non-empty column names. |
| `python` | `'jamovi'` or `'system'`; default `'jamovi'`. |
| `service_code` | Optional Python definitions executed before `code` in the same call/namespace. |
| `return_columns` | Default FALSE. TRUE returns newly created columns; it never writes to your dataset automatically. |
| `figure_width`, `figure_height` | Positive integer initial dimensions, default 800 × 600, maximum 10000 each. |
| `python_info` | Default FALSE. TRUE requests an additional interpreter-information HTML result. |
| `timeout` | Integer 1–3600 seconds, default 60, **one total limit for all Python processes of the call** (per process before Pj 1.5.0). |
| `checkpoint` | Optional function, default `NULL`, since Pj 1.5.0. Called about every 200 ms while Python runs, including System Python on the Flatpak host. If it signals jamovi's restart condition, Python and its child processes are terminated and the condition reaches the caller unchanged. Typical use: `function() private$.checkpoint(flush=FALSE)`. |

Pass `checkpoint` from the calling analysis's `.run()`, not a checkpoint from
another analysis. A host `tryCatch` must rethrow conditions with
`identical(error$code, 'restart')` before displaying ordinary errors; see the
complete R6 example. The callback is cooperative, not a worker thread: it
should return promptly and should not modify the dataset or draw results.

Library probing, optional archive preparation and the main Python process
share one elapsed-time deadline. An expired budget prevents a later Python
phase from starting. A bootstrap timeout is also `mzPjServiceError` with
`kind='timeout'`. This is an execution budget, not a hard real-time guarantee:
process startup/cleanup and polling take time. On Flatpak, cleanup confirmation
can add a short bounded wait after cancellation or timeout.

Each response's `service` metadata additionally identifies `runner` (`processx`)
and `checkpoint_enabled`. The latter is true only when this call
actually supplied a callback. `transport` continues to
mean `json-file` or `stdio`, independently of the R process-launching library.
API version, item types and host-owned Output synchronization are unchanged.

All Python descendants started by a processx call belong to that call and are
cleaned up before it returns, including after successful parent exit. Do not
start background servers/jobs expecting them to survive the service call.
Cleanup uses processx/ps for direct execution. For System Python outside the
Flatpak sandbox, an internal standard-library Python guard also monitors the
host process and cleans descendants carrying the call's inherited environment
token. The runner waits for a cleanup acknowledgement and removes its internal
control messages from the returned output. Stopping only the sandbox launcher
would not establish host cleanup. Test unusual detached-process behavior on
target platforms, particularly macOS. Python and script inputs remain trusted
code, not a sandbox. No new Python package is required by the host guard.

The timeout is one total deadline for the supplied-library bootstrap and the run.
The call is still blocking and no
asynchronous job handle is exposed. Without `checkpoint`, the host waits until Python
ends or the deadline expires. With `checkpoint`, jamovi can cancel the analysis when
the user changes an option while Python is running. A host remains responsible for
its analysis lifecycle.

The connector in `examples/mzPj_connect.R` returns `run` as a wrapper that accepts
`checkpoint` and ignores it when the installed Pj is older than 1.5.0
(`service$can_cancel` is then `FALSE`), so a host can pass it unconditionally.

`service_code` is useful for helpers shared by the main code within one call:

```r
response <- service$run(
    service_code = 'def doubled(values): return [2 * x for x in values]',
    code = 'mzpjShowTable([{"Total": sum(doubled(data["x"]))}], name="total")',
    data = data.frame(x = 1:3)
)
```

Definitions do not survive the next call. For larger scripts put trusted Python
source in your own module's `inst/` resources and read it with `system.file()` and
`readLines(..., encoding='UTF-8')`. Send user parameters as serialized data or JSON,
not by interpolating their text into Python statements. If embedding Base64 in a
Python string, remove CR/LF from the encoded value.

## 4. Data and available libraries

Python receives `data` as a dictionary mapping column names to lists, not as an R
object or an automatic pandas DataFrame. Factors are supplied as labels; missing
values become `None`, following the editor serialization contract. Inspect the
[Python results guide](PYTHON_RESULTS_GUIDE.md) and the main README
for the dataset conventions. Your host must supply exactly the selected columns
it intends to expose; an ID column is not automatically a statistical predictor.

- **jamovi Python** is supplied with jamovi. Only packages present in that
  interpreter and explicitly supplied by Pj/your module are available.
- **System Python** is optional and must be installed/configured by the user.
  Its installed scientific packages are separate from jamovi Python's packages.
- Pj supplies D3 and its prepared plotting helpers for both interpreters. For
  example `mzpjShowHistogram` returns an HTML/D3 item without requiring matplotlib.
- Pj also supplies eight optional pure-Python libraries. Activate them explicitly
  with `mzpjUseLibrary('sympy')`, for example. Do not assume an unactivated library
  is importable. See [bundled libraries](mzPj_bundled_libraries.md),
  [D3 helpers](mzPj_d3_plots.md), [teaching plots](mzPj_teaching_plots.md) and
  [linked plots](mzPj_linked_d3.md).
- pandas, matplotlib and other user-installed packages are not installed by this
  API. Handle missing imports in the selected interpreter with useful messages.

On Linux Flatpak, System Python runs on the host via `flatpak-spawn --host`.
The required host permission is outside Pj's control. See the
[Linux guide](mzPj_linux_system_python.md). Do not silently change a user's Flatpak
permissions. A recognized launcher permission failure returns a diagnostic condition.

## 5. Response contract

The result is a list of class `mzPjServiceResult` with `items` and `service`.
`service` includes the API/module metadata plus `python` and `transport`
(`json-file` or `stdio`). Iterate by item `type` and explicit `name`; do not rely
on the absolute position of an item, particularly when `python_info=TRUE`.

| Item type | Core fields and host handling |
|---|---|
| `Preformatted` | `name`, `content`: console text; display as plain text. |
| `Text` | `name`, `content`: Markdown; use the host's declared Text result. |
| `Html` | `name`, `title`, `content`: trusted markup, possibly JavaScript; set a declared host Html result. |
| `Svg` (since 1.4.0) | `name`, `title`, `content`: native client-rendered figure; map to a host `jmvcore::Svg` result and call `setContent()`. Used by `mzpjShowChart(..., static=True)`. Not present in the published 1.3.0 release. |
| `Table` | `name`, `title`, `columns`, `rows`, `notes`, `footnotes`, `symbols`, `transpose`: construct/update your declared native table. |
| `Image` | `name`, `title`, `width`, `height`, `state`: Base64 PNG and initial display dimensions. The host must implement its image state/renderer. |
| `Output` | Returned column descriptions/values; map explicitly to the host's own declared Output, respecting row alignment and ownership. |

A Table's column definitions have generated IDs `c1`, `c2`, etc., display `title`,
`type` (`text`, `integer`, `number`), `format` and optional grouping metadata.
Rows are ordered lists aligned with `columns`. JSON null cells become R NULL;
convert these to NA when populating a jamovi native table. Do not confuse the
positions or generated IDs with your own `.r.yaml` column names. Validate the
expected table shape before replacing existing rows. Formatting, notes and
annotations are not automatically copied into your declared native table.

The host owns titles, visibility, errors, native cell formatting, images and
Outputs. A returned item does not automatically create a corresponding native
result, change an option, write a file or add a dataset column.

## 6. Complete adaptable module example

The following five source files form an example analysis to add to your own
module, not a separate laboratory distributed with Pj:

- [serviceDemo.a.yaml](examples/serviceDemo.a.yaml): selected variable and interpreter.
- [serviceDemo.r.yaml](examples/serviceDemo.r.yaml): native table, Html plot and status.
- [serviceDemo.u.yaml](examples/serviceDemo.u.yaml): variable supplier and interpreter UI.
- [serviceDemo.b.R](examples/serviceDemo.b.R): R6 caller, native result mapping and errors.
- [mzPj_connect.R](examples/mzPj_connect.R): optional dependency discovery.

Copy the three YAML files to your module's `jamovi/` and the two R files to `R/`.
Adapt the menu group, analysis names, titles and variable/result definitions to
your module. Its R dependencies include jmvcore and R6; the connector uses base
R/utils. The host does not need to import jsonlite just to call the Pj API.
Compile with your normal jamovi module toolchain; generated `.h.R` files are not
provided or edited manually. Keep code comments in your own preferred language;
this repository's internal examples use Italian comments and English UI strings.

The example computes N/mean from finite observations, returning a native table
and a histogram using Pj's prepared D3 helper. The host passes a canonical `x`
column instead of interpolating an arbitrary dataset name into Python code.
No additional Python package is required. Test it with both interpreters, missing
values, no complete data, missing/outdated Pj and a Python exception.

## 7. Errors and stale results

Python and execution failures raise `mzPjServiceError`, an R error condition with
`message`, `kind`, optional `details` and optional `help_html`. Kinds currently
include `python`, `interpreter`, `process`, `timeout`, `protocol`, `flatpak`.
Invalid API arguments raise ordinary R argument errors before execution.

The restart condition raised by `checkpoint` (an error whose `code` is `'restart'`) is
not converted into `mzPjServiceError`. A host that catches errors with
`tryCatch(error=...)` must rethrow it with `if(identical(error$code,'restart'))stop(error)`;
it is not a failure to show to the user.

```r
tryCatch(service$run(code='raise ValueError("Demonstration")'),
    mzPjServiceError = function(error) {
        message(error$kind, ': ', conditionMessage(error))
    },
    error = function(error) message(conditionMessage(error)))
```

Do not paste arbitrary error text into HTML: escape it or use a plain-text result.
Pj's optional `help_html` is module-generated diagnostic markup for a recognized
Flatpak setup problem or an output-size limit. A Python exception does not return partially successful
items. On failure, clear/hide obsolete computed results as appropriate.

Avoid collapsing valid results while Python is running: configure visibility in
`.init()` from options, keep the container present during a valid rerun, and
replace results only after a complete valid response. Test init/load/run as well
as final values. Skip replacing byte-identical HTML on the result instance;
do not override the global Html prototype. Native Html may still rebuild changed
content; this example does not promise incremental D3 updates or zero redraws.

## 8. Trust, portability and limits

Pj 1.4.0 adds aggregate output-size protection. See
[Output size protection](mzPj_output_size.md) for budgets, the `result_size`
condition, recovery and the calling module's responsibility for its own full
analysis response. Published 1.3.0 packages do not contain this protection.

Python code runs with the permissions of the selected process; this is not a
sandbox. Rendering returned HTML runs its JavaScript. Use module-authored trusted
code and escape user data. The host must not accept arbitrary uploaded scripts
while presenting the feature as a restricted calculation service.

The API has no dependency on the local PjServiceLab or ClinicoPathPj experiments.
Those laboratories are not included in the repository or JMO. Platform checks,
source provenance and actual test results belong to release notes; a build alone
is not desktop GUI approval. Test cross-module discovery, Python packages and
lifecycle in Windows, Linux Flatpak, Intel Mac and Apple Silicon where supported.

## 9. Planned cross-chart interactions

After Pj is accepted into the jamovi Library, plan public helpers for linked
study/row selection across separate graphics, initially forest–funnel. Existing
paired/interaction explorers link their own panels; API 1 does not currently
provide generic cross-result linking. The maintainer deferred that work during
MetaPj development. See the [roadmap](ROADMAP_INTERAZIONI_GRAFICI_IT.md)
for identity, selection, lifecycle, resource-sharing and validation requirements.
