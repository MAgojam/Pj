"""Remove only byte-identical OMV copies from the installed R package in a JMO.

jamovi compiler installs the source directory directly, bypassing .Rbuildignore.
Data-library originals under Pj/data/ remain intact. Other entries are preserved.
"""
import argparse,hashlib,json,os,tempfile,zipfile
from pathlib import Path

def finalize(path):
    path=Path(path).resolve(strict=True)
    with zipfile.ZipFile(path) as source:
        names=source.namelist()
        if len(names)!=len(set(names)):
            raise ValueError('Duplicate ZIP member names require manual review.')
        remove=[]
        for name in names:
            if name.startswith('Pj/R/Pj/data/') and name.lower().endswith('.omv'):
                original='Pj/data/'+name.removeprefix('Pj/R/Pj/data/')
                if original not in names or source.read(name)!=source.read(original):
                    raise ValueError('OMV package copy is not identical to its data-library original: '+name)
                remove.append(name)
        hashes={name:hashlib.sha256(source.read(name)).hexdigest() for name in names if name not in remove}
        if remove:
            handle,temporary=tempfile.mkstemp(prefix='pj-finalize-',suffix='.jmo',dir=path.parent)
            os.close(handle)
            try:
                with zipfile.ZipFile(temporary,'w') as target:
                    target.comment=source.comment
                    for info in source.infolist():
                        if info.filename not in remove:target.writestr(info,source.read(info.filename))
                with zipfile.ZipFile(temporary) as check:
                    assert set(check.namelist())==set(hashes)
                    for name,digest in hashes.items():
                        assert hashlib.sha256(check.read(name)).hexdigest()==digest,name
                # Close the source before atomic replacement, also on Windows.
                source.close()
                os.replace(temporary,path)
            finally:
                if os.path.exists(temporary):os.unlink(temporary)
    return dict(jmo=str(path),removedIdenticalCopies=remove,remainingEntriesVerified=len(hashes),
                dataLibraryOmv=[n for n in hashes if n.startswith('Pj/data/') and n.endswith('.omv')],
                sha256=hashlib.sha256(path.read_bytes()).hexdigest())

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('jmo',type=Path)
    parser.add_argument('--report',type=Path)
    args=parser.parse_args();result=finalize(args.jmo)
    if args.report:args.report.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print('JMO verified:',len(result['removedIdenticalCopies']),'identical OMV copies removed;',len(result['dataLibraryOmv']),'data-library datasets preserved.')
