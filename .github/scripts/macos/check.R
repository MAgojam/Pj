# Prova il pacchetto compilato in R jamovi e registra separatamente gli esiti.
args <- commandArgs(trailingOnly=TRUE)
root <- normalizePath(args[1])
out <- normalizePath(args[2])
app <- '/Applications/jamovi.app/Contents'
libs <- list.dirs(file.path(root,'build'), recursive=FALSE, full.names=TRUE)
libs <- libs[file.exists(file.path(libs,'Pj/DESCRIPTION'))]
stopifnot(length(libs)==1L)
.libPaths(c(libs,file.path(app,'Resources/modules/base/R'),file.path(app,'Resources/modules/jmv/R'),.libPaths()))
library(Pj)
jmvcore:::initProtoBuf()
# Il decoder deve provenire dal modulo o dall'app, non da librerie del runner
# che potrebbero mascherare una dipendenza mancante nel pacchetto.
pngPath <- normalizePath(find.package('png'),winslash='/')
stopifnot(any(vapply(c(libs,app),function(base)
    startsWith(pngPath,paste0(normalizePath(base,winslash='/'),'/')),logical(1))))
decoded <- png::readPNG(png::writePNG(matrix(1,nrow=2,ncol=2)))
stopifnot(identical(dim(decoded),c(2L,2L)))
cat('PNG decoder:',pngPath,'; encode/decode PASSED\n')
source(file.path(root,'tests/mzPj_macos_python.R'))
embedded <- getFromNamespace('.mzPj_findPython','Pj')()
external <- getFromNamespace('.mzPj_findSystemPython','Pj')()
cat('Embedded Python:',embedded,'\nSystem Python:',external,'\n')
writeLines(c(paste('Embedded:',embedded),paste('System:',external)),file.path(out,'python-paths.txt'))
stopifnot(length(embedded)==1L,nzchar(embedded),file.exists(embedded),file.exists(external))
source(file.path(root,'tests/mzPj_process_runner.R'))
for(python in c(embedded,external))mzPjTestProcessRunner(root,python)
source(file.path(root,'tests/mzPj_service_process.R'))
embeddedVersion <- trimws(system2(embedded,c('-c',shQuote("import sys; print(str(sys.version_info.major)+'.'+str(sys.version_info.minor))")),stdout=TRUE))
embeddedLib <- file.path(app,'Resources/lib',paste0('python',embeddedVersion))
cat('Embedded app libraries:',embeddedLib,'\n')
pythonCall <- function(python,args,...) {
    # Imposta il percorso soltanto nel processo embedded di prova, non nel System.
    if(identical(python,embedded) && dir.exists(embeddedLib)) {
        prefix <- paste0("import os,sys,runpy; sys.path.insert(0,",jsonlite::toJSON(embeddedLib,auto_unbox=TRUE),
                         "); script=sys.argv[1]; sys.path.insert(0,os.path.dirname(os.path.abspath(script))); sys.argv=sys.argv[1:]; runpy.run_path(script,run_name='__main__')")
        return(system2(python,c('-B','-c',shQuote(prefix),args),...))
    }
    system2(python,c('-B',args),...)
}
allModes <- c('jamovi','system')
scientificModes <- character()
profiles <- list()
for(index in seq_along(c(embedded,external))) {
    mode <- allModes[index]
    raw <- suppressWarnings(pythonCall(c(embedded,external)[index],
        shQuote(file.path(root,'.github/scripts/macos/probe-python.py')),stdout=TRUE))
    writeLines(raw,file.path(out,paste0('python-',mode,'.json')))
    profile <- jsonlite::fromJSON(paste(raw,collapse='\n'),simplifyVector=FALSE)
    profiles[[mode]] <- profile
    if(any(vapply(profile$packages,function(p)identical(p$state,'broken'),logical(1))))
        stop('Installed scientific package cannot load: ',mode,'; see python-',mode,'.json')
    stopifnot(is.null(attr(raw,'status')) || attr(raw,'status')==0L)
    if(isTRUE(profile$scientific_ready)) scientificModes <- c(scientificModes,mode)
    else cat(mode,': NumPy/SciPy unavailable; scientific tests NOT RUN, recorded separately.\n')
}
# Il System della CI e' predisposto esplicitamente con le due dipendenze.
stopifnot('system' %in% scientificModes)
scientificNotRun <- setdiff(allModes,scientificModes)
writeLines(if(length(scientificNotRun))paste('NOT RUN:',scientificNotRun,
    '- NumPy/SciPy unavailable; independent SciPy/NumPy reference suites only.')
    else 'None: scientific dependencies loaded in both interpreters.',
    file.path(out,'SCIENTIFIC_TESTS_NOT_RUN.txt'))
for (index in seq_along(c(embedded,external))) {
    python <- c(embedded,external)[index]
    mode <- c('jamovi','system')[index]
    stopifnot(system2(python,c('--version'))==0L)
    for(nativeTest in 'tests/mzPj_native_libraries.py')
        stopifnot(pythonCall(python,shQuote(file.path(root,nativeTest)))==0L)
    stopifnot(pythonCall(python,shQuote(file.path(root,'tests/mzPj_libraries.py')))==0L)
    tests <- c('mzPj_environment.py','mzPj_plots.py','mzPj_chart.py','mzPj_plotly.py','mzPj_plotly_helpers.py','mzPj_accordions.py','mzPj_figure_dimensions.py','mzPj_barber_johnson.py','mzPj_numeric.py')
    if(mode %in% scientificModes) tests <- c(tests,'mzPj_data.py','mzPj_meta.py')
    for(test in tests)
        stopifnot(pythonCall(python,shQuote(file.path(root,'tests',test)))==0L)
    stopifnot(pythonCall(python,shQuote(file.path(root,'tests/mzPj_colorsys_fallback.py')))==0L)
}
externalTestArgs <- c('--vanilla',file.path(root,'tests/mzPj_external_environment.R'),root,external,
                      paste(.libPaths(),collapse=.Platform$path.sep))
stopifnot(system2(file.path(R.home(),'bin/Rscript'),vapply(externalTestArgs,shQuote,character(1)))==0L)
for(mode in allModes) {
    Pj::mzPjRunPython(paste0("mp=mzpjUseLibrary('mpmath'); sp=mzpjUseLibrary('sympy'); ",
        "assert abs(float(mp.sqrt(2))**2-2)<1e-12; assert sp.simplify('(x+1)**2-x**2-2*x')==1"),python=mode)
    cat(mode,'mpmath/SymPy full API PASSED\n')
}
stopifnot(system2(external,shQuote(file.path(root,'tests/mzPj_jmo_packaging.py')))==0L)
for(mode in scientificModes) Pj::mzPjRunPython("import numpy,scipy; print(numpy.__version__,scipy.__version__)",python=mode)
for(mode in allModes) for(script in c('82_native_inference.py','83_native_resampling_effects.py','84_native_comparisons_power.py')) {
    nativeCode<-paste(readLines(file.path(root,'pjscript',script),encoding='UTF-8'),collapse='\n')
    nativeResponse<-Pj::mzPjRunPython(nativeCode,python=mode,timeout=90)
    nativeTables<-Filter(function(x)identical(x$type,'Table'),nativeResponse$items)
    stopifnot(length(nativeTables)>=3L,all(vapply(nativeTables,function(t)length(t$rows)>0L,logical(1))))
    cat(mode,script,'native 1.2.0 examples full API PASSED\n')
}
# L'interazione usa pj_numeric; i riferimenti statsmodels rimangono separati.
interactionCode <- paste(readLines(file.path(root,'pjscript/79_interaction_model.py'),encoding='UTF-8'),collapse='\n')
for(mode in allModes) {
    interaction <- Pj::mzPjRunPython(interactionCode,python=mode)
    stopifnot(sum(vapply(interaction$items,function(item)identical(item$type,'Html'),logical(1)))>=1L,
              sum(vapply(interaction$items,function(item)identical(item$type,'Table'),logical(1)))==2L)
    cat(mode,'script79 interaction payload and native tables PASSED\n')
}
source(file.path(root,'tests/mzPj_output_sync.R'))
source(file.path(root,'tests/mzPj_service_api.R'))
source(file.path(root,'tests/mzPj_result_budget.R'))
preparationModes <- allModes
source(file.path(root,'tests/mzPj_preparation.R'))
exampleRoot <- readLines(file.path(out,'SERVICE_EXAMPLE_ROOT.txt'),warn=FALSE)[1]
for(scenario in c('available','missing')) {
    hostArgs <- c('--vanilla',file.path(root,'tests','mzPj_service_host.R'),root,exampleRoot,libs,scenario)
    stopifnot(system2(file.path(R.home(),'bin','Rscript'),vapply(hostArgs,shQuote,character(1)))==0L)
}
source(file.path(root,'tests/mzPj_flatpak_diagnostic.R'))
code <- paste(readLines(file.path(root,'pjscript/48_bundle_diagnostics.py'),warn=FALSE),collapse='\n')
for (prefix in c('Pj','Pjp')) for (mode in c('bundled','external')) {
    opt <- getFromNamespace(paste0(prefix,'Options'),'Pj')
    cls <- getFromNamespace(paste0(prefix,'Class'),'Pj')
    analysis <- cls$new(options=opt$new(code=code,python=mode),data=data.frame())
    analysis$run()
    stopifnot('bundle_diagnostics' %in% analysis$results$itemNames,
              grepl('ALL 8 LIBRARIES PASSED',analysis$results$get('console')$content,fixed=TRUE))
    cat(prefix,mode,'eight supplied libraries PASSED\n')
}
jsonlite::write_json(list(base_modes=as.list(allModes),scientific_modes=as.list(scientificModes),
    scientific_not_run=as.list(scientificNotRun),native_examples_modes=as.list(allModes),
    portable_numeric_modes=as.list(allModes),interaction_modes=as.list(allModes),
    desktop_gui='not tested'),file.path(out,'BACKEND_COVERAGE.json'),auto_unbox=TRUE,pretty=TRUE)
writeLines(c('PASSED: applicable native runtime, libraries, R6 Pj/Pjp and Output checks; desktop GUI not tested.',
             'Scientific coverage and tests NOT RUN are recorded in BACKEND_COVERAGE.json and SCIENTIFIC_TESTS_NOT_RUN.txt.'),
           file.path(out,'BACKEND_PASSED.txt'))
