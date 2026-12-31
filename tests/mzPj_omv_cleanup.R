# Regressione sullo staging OMV condiviso: sorgente corrente, senza ricompilare Pj.
library(Pj)
jmvcore:::initProtoBuf()
args <- commandArgs(trailingOnly=TRUE)
root <- normalizePath(if(length(args))args[1L] else '.',mustWork=TRUE)
sourcePath <- file.path(root,'R','mzPj_omv_service.R')
stopifnot(file.exists(sourcePath))

readRaw <- function(path) readBin(path,'raw',n=file.info(path)$size)
fixture <- function(name,marker) {
    path <- file.path(root,'data',name)
    conn <- unz(path,'metadata.json')
    on.exit(close(conn),add=TRUE)
    metadata <- jsonlite::fromJSON(paste(readLines(conn,warn=FALSE),collapse='\n'))$dataSet
    list(filename=name,content=gsub('[\r\n]','',jsonlite::base64_enc(readRaw(path))),
         # La preview sintetica identifica il sidecar; non verifica i dati del dataset.
         preview=list(marker=marker),source_name=name,
         row_count=metadata$rowCount,column_count=metadata$columnCount)
}
previousValue <- fixture('Pj_BCG_vaccine.omv','previous preview')
nextValue <- fixture('Pj_Service_D3.omv','next preview')
nextRaw <- jsonlite::base64_dec(nextValue$content)

freshService <- function() {
    service <- new.env(parent=asNamespace('Pj'))
    sys.source(sourcePath,service)
    service
}
raiseFailure <- function(kind) {
    if(kind=='interrupt')
        stop(structure(list(message='Injected staging interrupt',call=NULL),
                       class=c('interrupt','condition')))
    stop('Injected staging error',call.=FALSE)
}
checkSavedExport <- function(service,a,temp,state,bytes) {
    service$.mzPj_saveOmvExport(a)
    exported <- a$results$get('saveOmvFile')[[1L]]$result
    path <- file.path(temp,sub('{{SessionTemp}}/','',exported$path,fixed=TRUE))
    stopifnot(is.null(exported$status),identical(exported$filename,state$filename),
              identical(readRaw(path),bytes),identical(a$results$get('omvExport')$state,state))
}

runCase <- function(prefix,hasPrevious,scenario) {
    folder <- tempfile('pj-omv-cleanup-');dir.create(folder)
    on.exit(unlink(folder,recursive=TRUE),add=TRUE)
    temp <- file.path(folder,'temp');dir.create(temp)
    resources <- file.path(folder,'resources');dir.create(resources)
    cls <- getFromNamespace(paste0(prefix,'Class'),'Pj')
    opts <- getFromNamespace(paste0(prefix,'Options'),'Pj')
    a <- cls$new(options=opts$new(),data=data.frame(),datasetId='cleanup',analysisId=1L)
    a$.setResourcesPathSource(function(name,suffix)
        list(rootPath=resources,relPath=paste0(name,'.',suffix)))
    service <- freshService()
    if(hasPrevious)service$.mzPj_stageOmvExport(a,previousValue,inputKey='previous-key')
    previous <- a$results$get('omvExport')$state
    previousFiles <- sort(list.files(temp,full.names=TRUE))
    previousBytes <- lapply(previousFiles,readRaw)
    published <- FALSE
    value <- nextValue
    if(startsWith(scenario,'write')) {
        kind <- if(endsWith(scenario,'Interrupt'))'interrupt' else 'error'
        partial <- grepl('Partial',scenario,fixed=TRUE)
        service$writeBin <- function(object,con,...) {
            base::writeBin(if(partial)head(object,32L) else object,con,...)
            raiseFailure(kind)
        }
    } else if(startsWith(scenario,'preview')) {
        kind <- if(endsWith(scenario,'Interrupt'))'interrupt' else 'error'
        service$saveRDS <- function(object,file,...) {
            base::writeBin(charToRaw('partial sidecar'),file)
            raiseFailure(kind)
        }
    } else if(scenario=='publishedInterrupt') {
        nativeCheck <- getFromNamespace('.mzPj_checkNativeSize','Pj')
        service$.mzPj_checkNativeSize <- function(results) {
            nativeCheck(results)
            published <<- !identical(results$get('omvExport')$state,previous)
            raiseFailure('interrupt')
        }
    } else if(scenario=='nativeSizeError') {
        oversized <- jmvcore::Html$new(a$options,name='oversized')
        oversized$setContent(strrep('x',4L*1024L^2L+1024L))
        a$results$add(oversized)
    } else if(scenario=='invalidArchiveError') {
        value$content <- jsonlite::base64_enc(charToRaw('not an OMV archive'))
    } else if(scenario=='invalidValueError') {
        value$content <- 'invalid base64!'
    }
    if(scenario %in% c('success','null')) {
        service$.mzPj_stageOmvExport(a,if(scenario=='null')NULL else value)
        failure <- NULL
    } else {
        failure <- tryCatch(suppressWarnings(service$.mzPj_stageOmvExport(a,value)),
                            interrupt=identity,error=identity)
        stopifnot(inherits(failure,if(endsWith(scenario,'Interrupt'))'interrupt' else 'error'))
        if(scenario=='publishedInterrupt')stopifnot(published)
        if(scenario=='nativeSizeError')stopifnot(inherits(failure,'mzPjResultSizeError'))
    }
    if(scenario=='success') {
        state <- a$results$get('omvExport')$state
        path <- service$.mzPj_omvCachePath(a,state)
        stopifnot(identical(readRaw(path),nextRaw),identical(readRDS(paste0(path,'.rds')),value$preview),
                  identical(state$input_key,if(hasPrevious)'previous-key' else NULL),
                  identical(state$filename,value$filename),
                  identical(state$source_name,value$source_name),
                  identical(state$row_count,value$row_count),
                  identical(state$column_count,value$column_count),
                  !any(file.exists(previousFiles)),length(list.files(temp))==2L)
        checkSavedExport(service,a,temp,state,nextRaw)
    } else {
        # Stato e byte di entrambi i file precedenti devono essere identici.
        stopifnot(identical(a$results$get('omvExport')$state,previous),
                  identical(sort(list.files(temp,full.names=TRUE)),previousFiles),
                  identical(lapply(previousFiles,readRaw),previousBytes))
        if(scenario=='nativeSizeError')oversized$setContent('')
        if(hasPrevious)checkSavedExport(service,a,temp,previous,previousBytes[[1L]])
        if(scenario!='null') {
            # Dopo il rollback il servizio deve poter accettare un nuovo export.
            cleanService <- freshService()
            cleanService$.mzPj_stageOmvExport(a,nextValue,inputKey='recovery-key')
            state <- a$results$get('omvExport')$state
            path <- cleanService$.mzPj_omvCachePath(a,state)
            stopifnot(identical(state$input_key,'recovery-key'),
                      identical(readRaw(path),nextRaw),
                      identical(readRDS(paste0(path,'.rds')),nextValue$preview),
                      !any(file.exists(previousFiles)))
            checkSavedExport(cleanService,a,temp,state,nextRaw)
        }
    }
    cat(prefix,if(hasPrevious)'previous export' else 'first export',scenario,'PASSED\n')
}

scenarios <- c('writePartialInterrupt','writePartialError','writeCompleteInterrupt',
               'writeCompleteError','previewPartialInterrupt','previewPartialError',
               'publishedInterrupt','nativeSizeError','invalidArchiveError',
               'invalidValueError','success','null')
for(prefix in c('Pj','Pjp'))for(hasPrevious in c(FALSE,TRUE))
    for(scenario in scenarios)runCase(prefix,hasPrevious,scenario)
cat(length(scenarios)*4L,'shared OMV staging scenarios PASSED; no Python execution or build\n')
