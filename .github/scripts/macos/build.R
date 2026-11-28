# Compila il tag di rilascio con il runtime effettivo di jamovi, senza installare la UI.
args <- commandArgs(trailingOnly=TRUE)
root <- normalizePath(args[1])
out <- normalizePath(args[2])
app <- '/Applications/jamovi.app/Contents'
tools <- file.path(Sys.getenv('RUNNER_TEMP'), 'mzPj-build-tools')
dir.create(tools, recursive=TRUE, showWarnings=FALSE)
.libPaths(c(tools, file.path(app,'Resources/modules/base/R'),
            file.path(app,'Resources/modules/jmv/R'), .libPaths()))
options(repos=c(jamovi='https://repo.jamovi.org', CRAN='https://cloud.r-project.org'), timeout=600)
cat('R home:', R.home(), '\nR:', R.version.string, '\nPlatform:', R.version$platform, '\n')
if (!requireNamespace('node', quietly=TRUE)) install.packages('node', lib=tools, type='source', INSTALL_opts='--no-help')
# Pin the build-tool version for this jamovi 28.18 release instead of installing
# the latest package then rejecting it against the old 28.4 assertion.
install.packages('https://repo.jamovi.org/src/contrib/jmvtools_28.17.tar.gz',
                 lib=tools, repos=NULL, dependencies=FALSE, type='source', INSTALL_opts='--no-help')
stopifnot(as.character(packageVersion('jmvtools'))=='28.17')
library(jmvtools)
home <- file.path(app,'MacOS')
node <- Sys.which('node')
stopifnot(nzchar(node))
compiler <- getFromNamespace('jmcPath','jmvtools')()
nodeArch <- system2(node,c('-p',shQuote('process.arch')),stdout=TRUE)
stopifnot(nodeArch==if(Sys.getenv('EXPECTED_ARCH')=='arm64')'arm64' else 'x64')
cat('Node:',node,'architecture:',nodeArch,'\n')
stopifnot(system2(node,c(compiler,'--check','--home',shQuote(home)))==0L)
setwd(root)
status <- system2(node, c(compiler, '--build', shQuote(root), '--home', shQuote(home)))
stopifnot(status==0L)
version <- read.dcf(file.path(root,'DESCRIPTION'),fields='Version')[1,1]
stopifnot(grepl('^[0-9]+\\.[0-9]+\\.[0-9]+$',version))
package <- file.path(root,paste0('Pj_',version,'.jmo'))
stopifnot(file.exists(package))
stopifnot(system2(Sys.which('python3'),c(shQuote(file.path(root,'.github/scripts/finalize-jmo.py')),
    shQuote(package), '--report', shQuote(file.path(out,'jmo-packaging.json'))))==0L)
dest <- file.path(out,paste0('Pj_',version,'_macos_',Sys.getenv('EXPECTED_ARCH'),'_jamovi28.18.jmo'))
stopifnot(file.copy(package,dest,overwrite=FALSE))
writeLines(c(paste('R:',R.version.string),paste('Platform:',R.version$platform),
             paste('R.home:',R.home()),paste('jmvtools:',packageVersion('jmvtools'))),
           file.path(out,'runtime.txt'))
source(file.path(root,'.github','scripts','build-service-example.R'))
exampleRoot <- file.path(Sys.getenv('RUNNER_TEMP'),'mzPj-service-example')
mzPjBuildServiceExample(root,exampleRoot,home,node)
writeLines(exampleRoot,file.path(out,'SERVICE_EXAMPLE_ROOT.txt'))
