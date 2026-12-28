# Pj — Python inside jamovi

Development candidate **1.9.1** requires **jamovi 29.0.0 or later**.
See the [candidate notes](docs/mzPj_release_1_9_1.md) and
[note italiane](docs/mzPj_release_1_9_1_it.md) for the native Help update.
It integrates **pj_stats_rust 1.2.0**, with 73 native statistical functions:
distributions, exact contingency tests, multiple regression/HC3, rank tests,
resampling, effect-size intervals, multiple comparisons and prospective power.
Examples **82–84** demonstrate the new functions in both interpreters.
The public service API remains **version 1**. macOS compatibility fixes isolate
System Python from inherited jamovi settings and supply colorsys only when absent.
See the [release notes](docs/mzPj_release_1_9_0.md) and
[Italian notes](docs/mzPj_release_1_9_0_it.md).

**Library review:** Pj/Pjp is awaiting assessment and acceptance into the official
jamovi module library. GitHub availability and local test results do not imply acceptance.

**Native Help in jamovi 29:** open the Help panel while selecting Pj Editor or
Pj Editor plus. Each editor has its own guide, with shared pages for execution,
data/outputs, results, graphics, libraries, native statistics, short examples and
troubleshooting. Start with the [Help index](jamovi/docs/index.md). Examples are
copied into the editor and executed with Run; reading Help does not run code.
The jamovi 29 compiler produces ES module UI bundles, so this candidate declares
minApp 29.0.0. The published Pj 1.9.0 release retains its earlier requirements.
Windows desktop acceptance is PASSED for Pj/Pjp with Embedded and System Python,
including pj_numeric and the interaction-panel spacing. macOS CI and desktop
acceptance remain separate.

The embedded interpreter's scientific packages depend on the jamovi distribution.
The candidate includes [pj_numeric 0.1.0](docs/mzPj_numeric.md), a focused portable
library using the already supplied mpmath dependency. Data preparation, effect-size
helpers and OLS/HC3 interaction now work without NumPy/SciPy. Activate the library
with `mzpjUseLibrary('pj_numeric')`; example 85 is self-contained. This does not
replace NumPy/SciPy or support arbitrary scripts written for their APIs.
Check Python info for examples that explicitly require external packages; Pj does
not install them into the app. macOS CI records independent reference suites not
run, while treating an installed package that fails to import as an error.

The existing hospital Barber–Johnson helper and Svg/Image resizing fixes remain
available. On affected Linux installations the native resize handle remains
unresponsive; use per-function dimensions or Settings.

Try the public Python API from Rj with three examples: [libraries and calculations](rjusepj/01_pj_api_libraries.R), [tables and graphics](rjusepj/02_pj_api_graphics.R), and [optional System libraries](rjusepj/03_pj_api_system_libraries.R).
[English instructions](rjusepj/README.md) · [Guida italiana](docs/mzPj_rj_api_it.md).
No Pj editor analysis is opened; the current dataset remains unchanged.

Native Rust binaries and their loader are included for Windows x64, Linux x64,
macOS Intel and macOS Apple Silicon. Their corresponding Rust source, Python helpers and independent tests are
public in [pj_stats_rust](https://github.com/MAgojam/pj_stats_rust).
Pj 1.9.0 packages the verified 1.2.0 binaries from source commit
`978513b5abb2af70390365e5cc29a8968b30c41d`; it does not rebuild native code.
Platform build
and backend checks are recorded separately from desktop visual acceptance.

Complete library manuals, with guided examples and repeated-measures models:
[Italian PDF](docs/manuals/Pj_1.9.0_Libraries_IT.pdf),
[English PDF](docs/manuals/Pj_1.9.0_Libraries_EN.pdf).
Editable DOCX versions are available in the same directory.

Python function handbook: [English](docs/mzPj_python_functions.md) ·
[Italiano](docs/mzPj_python_functions_it.md). Features identify their required Pj version.

Version **1.6.0** adds built-in `mzpjReadOmv()` and `mzpjWriteOmv()` for
dataset-only files, available in either editor and through API1. It also fixes
the native result-size check for images awaiting rendering. See the OMV guides
in [English](docs/mzPj_omv.md) and [Italian](docs/mzPj_omv_it.md).

Pj provides a separate, initially empty **`dataext`**. In Settings,
**External OMV files** offers **Read...**, **Save...** and an optional Results
preview of ten rows and all columns. Read and preview do not execute the script;
Save writes the last successful external dataset without using Output or
replacing the open dataset. Sorting, column combination, wide/long and validated
merge helpers can work with `data` or `dataext`. No preparation call is needed.
See the external workflow in [English](docs/mzPj_dataext.md) and
[Italian](docs/mzPj_dataext_it.md), and the [function reference](docs/mzPj_datasets.md).

<img src="inst/extdata/mzPj_icon_python.png" alt="Pj icon" width="96">

Pj is designed to complement **Rj**, which provides an editor for R code in
jamovi, by meeting the corresponding need for a **Python code editor**. It gives
users access to their dataset and displays Python results alongside the analysis,
using either jamovi's embedded Python or a separately installed system Python.

Pj also extends the editor workflow with structured results: Markdown text, HTML,
PNG images, native jamovi tables and styled HTML tables. Dedicated Python
functions — `mzpjShowText`, `mzpjShowHtml`, `mzpjShowImage` and `mzpjShowTable` —
make these result objects available directly from user scripts. They work with
both interpreters without requiring additional Python packages; optional plotting
and data-analysis libraries depend on the selected environment.

The module includes two analyses:

| Analysis | Purpose |
|---|---|
| **Pj Editor** | Write Python code and access dataset columns through the editor; version 1.4.0 also returns new dataset columns. |
| **Pj Editor plus** | Select variables explicitly and optionally return newly created columns to the dataset. |

Pjp extends the shared Pj implementation. Both analyses use the same editor,
Python result functions and external service-script support.

**Version 1.4.0** includes the refined toolbar/popup, Chart.js and Plotly,
native figure export, output-size protection, data preparation and study-level
meta-analysis helpers. Both editors support dataset Outputs. The public
Python service API remains version 1. Version 1.5.0 adds processx execution,
cooperative cancellation and a shared service timeout, including System Python
reached through the Linux Flatpak host launcher.

**Chart.js:** Pj provides `mzpjShowChart` for offline
Canvas charts with either Python interpreter. See the
[Chart.js guide](docs/mzPj_chartjs.md) and scripts 53–57, including an optional
native static figure for Office export (`static=True`) and a floating legend.
Available in Pj 1.4.0 or newer.

## Features

Pj 1.4.0 bundles the Python distribution and required
dependencies, with `mzpjShowPlotly()` using offline native HTML script resources
in the editor and a portable service API fallback. See the
[Plotly guide](docs/mzPj_plotly.md). Available in Pj 1.4.0 or newer.
Optional `static=True` supplies one static native figure for document export;
default `static=False` stays interactive without image-capture overhead.
Example59 exposes this choice as its `STATIC` flag.

Pj 1.4.0 also guards aggregate output size before transmission
to jamovi, with an explanatory message and service API condition. See
[Output size protection](docs/mzPj_output_size.md). This protection requires Pj 1.4.0 or newer.

Pj 1.4.0 also supports `result_type='svg'` on the ten D3 helpers for
native figure/document export, retaining Results interactions. See the
[D3 export guide](docs/mzPj_d3_export.md) and example58. Earlier 1.3.x packages do not include this addition.

Version **1.3.0** adds a public Python execution service for other jamovi modules.
A host can keep its R6 analysis, options and native results while calling
`mzPjRunPython()` with selected data and trusted Python code. Both interpreters,
Pj's structured result helpers, bundled pure-Python libraries and D3 helpers
are available without opening an editor. The caller controls result rendering,
errors and dataset outputs. See the [developer integration guide](docs/mzPj_service_api.md)
and its complete adaptable R6/YAML example. Since 1.5.0 the API uses `processx`
for both interpreters, including the Linux Flatpak host route;
experimental laboratory modules are not distributed with Pj.

The **1.2.1 portability update** corrects discovery of jamovi's
embedded Python on macOS. It locates the interpreter relative to the app that
contains R, including relocated apps and framework symlinks. Intel and Apple
Silicon package and automated backend checks passed with jamovi28.14, embedded
Python3.11.9 and System Python3.14.7. Windows/Linux regression checks also passed.
Manual use on an Apple Silicon Mac was reported PASSED on 25 October 2026.
Manual Intel Mac validation remains pending; its automated backend checks passed.

Version **1.2.0** adds eight explicitly activated pure-Python
libraries: SymPy, mpmath, Jinja2, MarkupSafe, tabulate, uncertainties, SimPy and
more-itertools. They are supplied with Pj for both interpreters, with no pip or
network access needed at run time. Activate one with `mzpjUseLibrary('sympy')`,
or inspect the catalog with `mzpjListLibraries()`. See the
[bundled-library guide](docs/mzPj_bundled_libraries.md) and examples 43–51.
The update also includes targeted Linux Flatpak/System Python setup diagnostics.

Version **1.1.0** adds ten general D3 plotting functions: scatter plots,
histograms, box plots, bars, lines, supplied intervals, normal and test-distribution
explorers, linked correlation matrices and individual paired profiles. They work
with either Python interpreter without additional scientific libraries. See the
[D3 plotting guide](docs/mzPj_d3_plots.md),
[university teaching examples](docs/mzPj_teaching_plots.md) and
[linked explorer guide](docs/mzPj_linked_d3.md).

The teaching examples use jamovi's built-in Tooth Growth, Bugs, Iris and Big 5
datasets, or require no dataset. The maintainer confirmed all standalone examples
01–42 working; the four existing Pj Data Library OMVs are retained unchanged,
and Learning Lab adds a fifth document with Pj and Pjp teaching analyses.
Calculations in some teaching scripts require libraries specified in their headers,
separately from the dependency-free plotting functions.

- Python editor with syntax highlighting, completion and error locations.
- Load and save UTF-8 Python scripts; preserve editor drafts in `.omv` documents.
- Combine reusable functions in an external service script with analysis code in the editor.
- Display console output, Markdown text, HTML, PNG images and native jamovi tables.
- Create HTML tables with colors, zebra stripes, transposition, collapsible sections,
  fixed headers and configurable scrolling.
- Use the bundled D3 library with either Python interpreter.
- Display interpreter details and detected libraries without mixing them into the console output.

## Requirements and platform status

Version **1.2.0** includes targeted Linux Flatpak/System Python setup diagnostics. See the
[Linux System Python guide](docs/mzPj_linux_system_python.md).

Install jamovi **29.0.0 or newer** for this Pj 1.9.1 candidate and a module build for your operating system. System Python is
optional: jamovi Python is supplied by jamovi itself.

The 1.2.0 Windows and Linux packages were compiled and installed using jamovi
**28.14.0.0**; the Linux build used **Ubuntu 26.04 WSL2** and the desktop Flatpak
environment. Package checks verified all five Data Library documents, supplied
resources and exclusion of standalone scripts. Backend checks passed with both
interpreters on both systems, including calculated-column creation/removal and
independent R numerical references for the Learning Lab analyses. The declared
minimum for those historical 1.2.0 builds was **28.3**; Pj 1.9.0 declares **28.18.0**.

Earlier clean-clone compilation and all four Pj Data Library examples were
verified by the maintainer on **Ubuntu 26.04 LTS**, as well as Windows. These
four OMVs are retained alongside Learning Lab. Version 1.2.1 adds separate
macOS Apple Silicon (arm64) and Intel (x86_64) packages built with jamovi28.14.
Both passed automated package and backend checks; Apple Silicon also passed
a reported manual desktop trial. Manual Intel desktop validation remains pending.

The core result functions do not require pandas or matplotlib. Examples using
these libraries require them in the selected interpreter, normally System Python.
Pj does not install Python packages or modify jamovi's embedded Python installation.
Its supplied pure-Python libraries are extracted into a separate user cache and
activated explicitly; they require Python **3.10 or newer**. This requirement
concerns the bundled-library feature, not every existing user script.
Use **Show Python info** to inspect the active environment; detection of a library
does not guarantee that all of its dependencies can be loaded.

## Installation

In jamovi, open the module library and use its option to install a module from a
local file. Select the `.jmo` built for your platform. The analyses appear under
**Python → Pj**.

Platform packages are published under
[GitHub Releases](https://github.com/MAgojam/Pj/releases). Select the matching
version and platform: **win64**, **linux**, **macos_x86_64** (Intel), or
**macos_arm64** (Apple Silicon). Release notes identify the jamovi build series used for macOS packages.
Each includes all five Data Library documents;
standalone `.py` examples are downloaded separately from the repository.

The `.jmo` files are release assets, not versioned source files. Version 1.2.0
retains the Pjp Output synchronization fix and the general D3 library, and adds
the supplied Python libraries and Learning Lab. Previous releases remain
available in the [release history](https://github.com/MAgojam/Pj/releases).

Sources and documentation are available in the
[Pj repository](https://github.com/MAgojam/Pj). Availability on GitHub does not imply availability from the
public jamovi module library. Release notes distinguish automated checks from
manual desktop validation. The reported Apple Silicon manual PASSED concerns
1.2.1; it is not a new manual approval of every subsequent service API feature.

## First analysis

1. Open **Pj Editor plus** and select the dataset variables you want to use.
2. Choose **jamovi Python** or **System Python** in the editor configuration.
3. Enter the following code and click the green Run button.

```python
print('Columns:', list(data))

mzpjShowTable(
    [{'Variable': name, 'Rows': len(values)} for name, values in data.items()],
    columns=['Variable', 'Rows'],
    name='column_overview',
    title='Dataset columns'
)
```

The dataset is supplied as `data`, a dictionary mapping column names to lists.
It is not automatically a pandas DataFrame. Missing values are represented by
`None`; factor labels and textual IDs remain text. An empty dataset supplies
an empty dictionary, so examples that need numeric observations may skip their
summaries or plots.

In **Pjp**, `data` contains only the selected variables, including an ID column
if you select it for labels. Unselected columns are unavailable to the script.
Selecting an ID does not automatically give it a statistical role; the script
decides which numeric columns enter its calculations.

Since Pj 1.4.0, new columns created through either editor's
`data` become Outputs owned by that analysis. Earlier 1.3.x supports this
in Pjp only. See [data preparation](docs/mzPj_data_preparation.md) for row
statistics, recoding, standardization and ranks, without new dependencies.
Each successful run replaces its Output set; rerunning without creating those
columns removes its previous Outputs. Original input columns and Outputs from
other analyses remain intact. Clear and failed runs do not request this removal.

In **Pj**, Run transfers all dataset columns by default. To transfer a subset,
start the editor with a first-line comment such as `# (group, before, after)`.
Use the actual column names from your dataset. The directive applies to Pj;
Pjp uses its explicit variable selection instead.

## Python result API

These names are provided by Pj/Pjp during execution; scripts do not import them
from a separate Python package.

| Name | Use |
|---|---|
| `mzpjShowText(content, name=None)` | Display Markdown text. Put headings inside the content. |
| `mzpjShowHtml(content, name=None, title=None)` | Display HTML, including interactive content. |
| `mzpjShowImage(png_data, name=None, title=None)` | Display PNG bytes or a binary buffer. |
| `mzpjShowTable(data, ...)` | Display a native jamovi table or an HTML table. |
| `mzpjFigureSize` | Dictionary containing the figure width and height available to scripts. |
| `mzpjResourcePath(filename)` | Obtain a temporary local path to a bundled module resource. |

`mzpjFigureSize` is a value, not a function. The legacy `show_*` names are not
supported. Explicit result names must begin with an ASCII letter and contain
only ASCII letters, digits and underscores. Reserved names and incompatible
duplicate names are rejected.

### General D3 plotting API

| Function | Graphic / interaction |
|---|---|
| `mzpjShowScatter` | Scatter with optional groups and observation selection |
| `mzpjShowHistogram` | Frequency or density histogram |
| `mzpjShowBoxPlot` | Box plots and optional individual observations |
| `mzpjShowBar` | Counts, means, sums or supplied category values |
| `mzpjShowLine` | Observed or precomputed profiles, with explicit gap handling |
| `mzpjShowIntervals` | Supplied estimates and labeled interval limits |
| `mzpjShowDistribution` | Normal population/sample-mean explorer with N, mean and SD controls |
| `mzpjShowCorrelation` | Pearson/Spearman matrix linked to scatter and brushing |
| `mzpjShowPaired` | Individual paired profiles linked to differences and group filters |
| `mzpjShowTestDistribution` | Theoretical t, chi-square and F tails and critical regions |

These functions create independent HTML results, with plot-size zoom, reset and
optional collapsible sections. They do not install libraries. Local controls do
not rerun Python or change the dataset; observation selections are descriptive
and do not silently refit inferential models. The guides document signatures,
missing-data rules, assumptions and each chart's interactions.

For a first D3 example, open **Big 5** in jamovi's Data Library and select
`Extraversion` and `Neuroticism` in Pjp:

```python
mzpjShowScatter(data, x='Extraversion', y='Neuroticism',
               title='Big 5: two personality scores')
```

For example, this HTML table works without an additional Python library:

```python
mzpjShowTable(
    [
        {'Group': 'Control', 'N': 25, 'Mean': 12.4},
        {'Group': 'Treatment', 'N': 26, 'Mean': 15.3}
    ],
    name='group_summary',
    title='Group summary',
    render='html',
    zebra=(None, '#eef4fa'),
    accordion=True,
    expanded=True,
    max_width=720,
    max_height=320,
    scroll='both',
    sticky_header=True
)
```

Native tables are the default. HTML-only options include colors, zebra stripes,
collapsible containers and viewport dimensions. Row indices in style definitions
start at **0**, counting data rows from the top. The full guide explains style
precedence, accepted colors, annotations, transposition and scroll modes.

PNG images use the figure-size settings. With both fields empty, large images
are fitted within 800 × 600 pixels without enlargement, preserving proportions.
Setting one dimension preserves proportions; setting both uses the requested
display dimensions. If matplotlib is available, ordinary `plt.show()` calls are
captured as jamovi image results.

## Service scripts and editor files

**Service…** selects a service `.py` file. It runs before the editor code in the
same Python namespace on every execution. Use it for imports, functions and
other reusable definitions. Its imports use the selected interpreter, so an
external script does not make system-only packages available to embedded Python.
Do not rely on Python variables surviving between runs.

The selected service file appears beside the button. Its **×** unloads the
service file without clearing the editor. Both controls have light tooltips;
the Service tooltip explains that its code is not shown in the editor. Pjp is
identified by a small **plus** subscript beside Editor.


The **Scripts** group contains **Load** and **Save**. The blue slider button
opens **Settings**; the blue play button runs the code.

**Scripts > Load** reads a `.py` file into the editor without executing it.
**Scripts > Save** exports the current editor contents, independently of the
service file. **Clear** empties the editor and its results while retaining the
selected service file and configuration; the next Run executes them again.

For this workflow, select your reusable helper file with Service… and load your
analysis script into the editor. Imports and functions defined by the helper
file are available directly to the editor code.

To use **two scripts together**, prepare two `.py` files on your computer:

1. `services.py`: imports and tested helper functions. Select it with
   **Service…**; it runs behind the scenes.
2. `analysis.py`: calls those helpers and creates the results. Read it into the
   editor with **Scripts > Load**, then edit it there as needed.
3. Select the Python interpreter and click **Run**. Pj executes the service
   first and the editor second, in the same fresh namespace on every run.

For example, save this as `services.py`:

```python
import statistics

def mzpjExampleSummary(values):
    clean = [value for value in values if value is not None]
    if not clean:
        raise ValueError('No non-missing observations are available.')
    return {'N': len(clean), 'Mean': statistics.mean(clean)}
```

Save this as `analysis.py`, replacing `score` with an existing numeric column
transferred to `data` (select it explicitly in Pjp):

```python
summary = mzpjExampleSummary(data['score'])
mzpjShowTable([{'Variable': 'score', **summary}], title='Score summary')
```

Service… does not insert the service code into the editor; Load does not select a
service file. Do not load the active analysis through Service… in this two-file
workflow, and do not import the service by its filename. **Scripts > Save** saves
only the editor code; retain your own source copy of the service file separately.
Both scripts use the same selected interpreter and its installed packages.

**Data Library examples use editor code only**, with Service… left empty, so users
can inspect and modify all example code directly. Separate service/editor
examples can be shared in response to questions on the jamovi forum; they are
not required to run the library documents.

Save the jamovi document as `.omv` to preserve the analysis and editor draft.
When reopening a document containing scripts, jamovi asks whether to enable code
execution. The maintainer has confirmed a Windows save, restart and reopen cycle
with the retained service script and editor code.

## Documentation and examples

After installing the module, open **Open → Data Library → Pj** and select
**BCG vaccine - REML and D3 forest plot**. The OMV contains the BCG dataset,
a Pjp analysis with selected variables and an editable Python script already in
the editor. Enable code execution when jamovi asks, then run with jamovi Python
or System Python; this example requires SciPy in the selected interpreter.
It displays native tables, a D3 forest plot with proportional zoom and the
risk-of-bias judgments supplied in the dataset. See the
[BCG example guide](docs/mzPj_bcg_example.md), including the optional calculated
dataset columns. The maintainer has confirmed successful loading and execution
from Data Library on Windows.

**Synthetic participants - pandas and matplotlib** contains a synthetic dataset
and an editable Pj script producing descriptive tables, a grouped boxplot and a
paired scatter plot. It requires **System Python with pandas and matplotlib
installed**. See the [pandas/matplotlib example guide](docs/mzPj_pandas_matplotlib_example.md)
for package requirements and usage. The maintainer has confirmed successful
loading and execution of both examples from Data Library on Windows, including
the BCG forest plot's prediction interval and pooled-effect reference line.

Two further editor-only examples are available:

- **Linear regression - linked D3 diagnostics**: Pjp native OLS tables and
  linked observed/fitted and residual plots; requires NumPy and SciPy in either
  Python interpreter. An optional ID labels points and is not a model predictor.
- **Paired measurements - interactive D3 explorer**: Pj HTML tables, individual
  trajectories, group means and 95% confidence intervals for mean change;
  requires SciPy in either interpreter. Group controls and linked selection
  support exploration while keeping statistical scales and estimates fixed.

See the [interactive examples guide](docs/mzPj_interactive_examples.md) for
settings, assumptions and interactions. The maintainer confirmed successful
loading and execution of all four examples from Data Library on Windows and
Ubuntu 26.04 LTS, including a clean GitHub clone and compilation on Ubuntu
(13 October 2026). All four Data Library
documents contain their complete example code in the editor, with Service… empty.

**Learning Lab - resampling and prediction**, added in 1.2.0, contains 96
synthetic students and two editable analyses. Pj explores paired changes,
bootstrap uncertainty and an omnibus permutation comparison of groups. Pjp
models follow-up score using initial score and study hours, with interactive
D3 prediction scenarios, leave-one-out validation and two optional output
columns. Both interpreters can use the pure-Python libraries supplied by Pj;
this example requires Python 3.10 or newer. All five Data Library documents
are included in the JMO; standalone files in `pjscript` are excluded.

- [Python results guide](docs/PYTHON_RESULTS_GUIDE.md): detailed function usage, parameters,
  errors, table styling and validation status.
- [Interactive examples guide](docs/mzPj_interactive_examples.md): regression
  diagnostics and paired measurements, including settings and interactions.
- [D3 plotting guide](docs/mzPj_d3_plots.md): general chart APIs and display options.
- [University teaching guide](docs/mzPj_teaching_plots.md): tests and models with built-in datasets.
- [Linked explorer guide](docs/mzPj_linked_d3.md): correlation, paired observations and theoretical test distributions.
- [Maintenance guide](docs/mzPj_maintenance.md): shared services, file responsibilities
  and platform considerations.

Ready-to-run examples are distributed as OMV documents in `data/`, with their
code in the editors. Reviewed standalone Python examples are also available in
[`pjscript/`](pjscript), with English comments and a
[step-by-step catalogue](docs/mzPj_examples.md). Download or clone these files
to use them with Scripts > Load or combine service/editor pairs using Service… and
Load. They are repository-only examples, excluded from R source packages and
JMO installation; adding or updating them does not require new JMO downloads.

The approved icon's transparent PNG is included in `inst/extdata`, alongside D3.
The editor embeds the approved SVG directly in its header code.
Use `mzpjResourcePath('mzPj_icon_python.png')` to access the approved icon's PNG during script execution
with either interpreter. The temporary path is removed when execution ends;
it also works when System Python runs on the Flatpak host.

## Executing trusted code

Python scripts execute with the permissions available to the selected interpreter.
Pj does not provide a malware scanner, an execution sandbox, a timeout or a memory
limit. System Python on a Flatpak installation runs on the host when that mode is
available. Enable and run scripts only when you trust their source and contents.

Raw HTML supplied to `mzpjShowHtml` can contain active content. HTML table values
are escaped by the table renderer; this does not make arbitrary Python scripts
or raw HTML safe. The jamovi prompt to enable code execution remains in place.

## Source conventions

Project source files use UTF-8 and LF line endings. Technical code comments are
in Italian. The editable Python scripts in `pjscript/` and public example OMVs use
English comments so users can follow and adapt them. Identifiers, interface labels, result messages and user documentation
are in English. Shared service filenames use the `mzPj_` prefix and underscores;
preserve their exact case on Linux and macOS. Third-party license notices retain
their original wording. Generated R help comments are user documentation and
remain in English.

## Native statistical backend and library manuals

Pj1.6.0 includes pj_stats_rust1.1.0 with classical and repeated-measures
statistics, seeded bootstrap, multiple testing, contingency tables and row
summaries without Python statistical dependencies. Pj 1.6.2 requires jamovi 28.18.0 or later.
Read the [English library manual](docs/mzPj_libraries_manual.md) or
[Italian manual](docs/mzPj_libraries_manual_it.md), also supplied as DOCX/PDF in
`docs/manuals`. The [RM guide](docs/mzPj_repeated_measures.md) explains model
hypotheses, subject alignment and corrections. Windows/Linux native candidates
are tested automatically; macOS Intel/Apple Silicon use GitHub Actions. Desktop
visual/export checks on the exact baseline precede the signed commit/release.

## Author and license

Author: **Maurizio Agosti**.
Maintainer: **Maurizio Agosti** — <magosti@gmail.com>.

Pj is licensed under **GNU GPL version 2 or later**, as declared in
[`DESCRIPTION`](DESCRIPTION); the GPL version 2 text is included in
[`COPYING`](COPYING), with the choice of later versions granted by that declaration.
Bundled third-party components retain their own notices:
[Brace/Ace license](jamovi/js/node_modules/brace/LICENSE) and
[D3 license](inst/licenses/mzPj_d3_LICENSE.txt).


Shared graphics: [shared D3 and Plotly renderers](docs/mzPj_shared_graphics.md), with example 77. Release publication is tracked separately from this source branch.

Guided Plotly helpers: [five plotting helpers](docs/mzPj_plotly_helpers.md), [guida italiana](docs/mzPj_plotly_helpers_it.md), example 78.


## Pj 1.9.0 documentation

Shared D3/Plotly renderers, five guided Plotly helpers, fitted interaction panels
and independent figure dimensions are covered by the updated
[library manual](docs/mzPj_libraries_manual.md) and
[manuale italiano](docs/mzPj_libraries_manual_it.md).
Word and PDF editions: [EN Word](docs/manuals/Pj_1.9.0_Libraries_EN.docx),
[EN PDF](docs/manuals/Pj_1.9.0_Libraries_EN.pdf),
[IT Word](docs/manuals/Pj_1.9.0_Libraries_IT.docx),
[IT PDF](docs/manuals/Pj_1.9.0_Libraries_IT.pdf).
Examples 78–84 cover graphics, model interpretation, size precedence and native statistics.
Native Svg/Image omit Html containers. Native backend 1.2.0 adds 47 functions without changing the public Pj service API.

## Native statistics 1.2.0

The complete manuals cover all 73 native function signatures and guided examples.
See also the [English guide](docs/mzPj_native_statistics_1_2.md) and
[Italian guide](docs/mzPj_native_statistics_1_2_it.md).
Backend checks cover Windows, Linux and both macOS architectures; desktop visual
acceptance for this update covers Windows and WSL2 with both Python interpreters.
The macOS desktop/quarantined-download check remains separate.
