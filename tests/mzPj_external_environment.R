# Regression: poisoned Python environment, cache bootstrap, API and editor call sites.
args <- commandArgs(TRUE)
root <- normalizePath(args[1], winslash='/')
python <- normalizePath(args[2], winslash='/')
if (length(args)>=3L)
    .libPaths(c(strsplit(args[3],.Platform$path.sep,fixed=TRUE)[[1]],.libPaths()))
library(Pj)
jmvcore:::initProtoBuf()
env <- new.env(parent=asNamespace('Pj'))
for (name in c('mzPj_process.R', 'mzPj_python_service.R', 'mzPj_service_api.R'))
    sys.source(file.path(root, 'R', name), envir=env)
env$system.file <- function(..., package='base', mustWork=FALSE) {
    if (package == 'Pj') return(file.path(root, 'inst', ...))
    base::system.file(..., package=package, mustWork=mustWork)
}
run <- function() {
    keys <- c('PYTHONHOME','PYTHONPATH')
    before <- Sys.getenv(keys, unset=NA_character_)
    on.exit(for (key in keys) {
        if (is.na(before[[key]])) Sys.unsetenv(key) else do.call(Sys.setenv,setNames(list(before[[key]]),key))
    }, add=TRUE)
    Sys.setenv(PYTHONHOME=file.path(tempdir(),'nonexistent-home'), PYTHONPATH=tempdir())
    poisoned <- Sys.getenv(keys)
    inherited <- env$.mzPj_runProcess(python, '-', 'print("must not start")', timeout=10)
    stopifnot(!is.null(attr(inherited,'status')), attr(inherited,'status') != 0L)
    fixed <- env$.mzPj_runProcess(python, '-', paste0('import os; assert "PYTHONHOME" not in os.environ;',
        'assert "PYTHONPATH" not in os.environ; print("external OK")'), mode='external',timeout=10)
    stopifnot(is.null(attr(fixed,'status')), 'external OK' %in% fixed, identical(Sys.getenv(keys),poisoned))
    stopifnot(is.null(env$.mzPj_pythonProcessEnv('bundled')))
    # Actual API path includes both cache discovery and the final Python process.
    env$.mzPj_findSystemPython <- function() python
    response <- env$mzPjRunPython('mzpjShowTable([{ "value": 1 / 7 }], name="precision")',
                                 python='system', timeout=30)
    item <- Filter(function(x)identical(x$name,'precision'), response$items)[[1]]
    stopifnot(abs(item$rows[[1]][[1]]-1/7)<1e-15,identical(Sys.getenv(keys),poisoned))
    # Simulate Darwin discovery with a real bundle path and an external candidate.
    folder <- tempfile('python-discovery-'); dir.create(folder)
    on.exit(unlink(folder,recursive=TRUE),add=TRUE)
    bundled <- file.path(folder,'jamovi.app/Contents/MacOS/python3')
    external <- file.path(folder,'external/bin/python3')
    for (path in c(bundled,external)) { dir.create(dirname(path),recursive=TRUE); file.create(path) }
    mac <- new.env(parent=env)
    sys.source(file.path(root,'R/mzPj_python_service.R'),envir=mac)
    mac$Sys.info <- function() c(sysname='Darwin')
    mac$Sys.which <- function(x) setNames(rep(bundled,length(x)),x)
    mac$Sys.getenv <- function(x,...) if(identical(x,'PATH')) dirname(external) else base::Sys.getenv(x,...)
    mac$.mzPj_findMacPython <- function(...) bundled
    found <- mac$.mzPj_findSystemPython()
    stopifnot(identical(normalizePath(found,winslash='/'), normalizePath(external,winslash='/')))
    editor <- readLines(file.path(root,'R/pj.b.R'))
    stopifnot(sum(grepl('mode=self$options$python',editor,fixed=TRUE))==2L)
    cat('Poisoned environment, full System API/cache, unchanged parent, Darwin discovery and editor wiring PASSED\n')
}
run()
