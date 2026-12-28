"""Aggiorna solo pj_numeric nel bundle, preservando byte e licenze dei terzi."""
import hashlib
import json
from pathlib import Path
import tempfile
import zipfile

root = Path(__file__).resolve().parents[2]
catalog_path = root/'inst/extdata/mzPj_python_libraries.json'
archive = root/'inst/extdata/mzPj_python_libraries.zip'
catalog = json.loads(catalog_path.read_text(encoding='utf-8'))
source = root/'inst/python/pj_numeric'
owned = {'pj_numeric/'+name: (source/name).read_bytes() for name in ('__init__.py','LICENSE.txt')}
owned['pj_numeric-0.1.0.dist-info/METADATA'] = (
    'Metadata-Version: 2.1\nName: pj_numeric\nVersion: 0.1.0\n'
    'Summary: Portable focused numerical tools for Pj\nLicense: GPL-2.0-or-later\n'
    'Requires-Python: >=3.10\nRequires-Dist: mpmath (==1.3.0)\n').encode()
with tempfile.TemporaryDirectory(dir=archive.parent, prefix='pj-numeric-stage-') as temporary:
    target = Path(temporary)/archive.name
    original = {}
    with zipfile.ZipFile(archive) as old, zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED) as new:
        for info in old.infolist():
            if info.filename.startswith(('pj_numeric/', 'pj_numeric-')):
                continue
            data = old.read(info)
            original[info.filename] = hashlib.sha256(data).hexdigest()
            new.writestr(info, data)
        for name,data in sorted(owned.items()):
            info = zipfile.ZipInfo(name, date_time=(2026,12,26,0,0,0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            new.writestr(info,data)
    with zipfile.ZipFile(target) as check:
        assert all(hashlib.sha256(check.read(name)).hexdigest()==digest for name,digest in original.items())
        assert all(check.read(name)==data for name,data in owned.items())
    target.replace(archive)
entry = dict(module='pj_numeric', distribution='pj_numeric', version='0.1.0',
             requires_python='>=3.10', dependencies=['mpmath'],
             licenses=['pj_numeric/LICENSE.txt'],
             provenance='Pj source inst/python/pj_numeric; GPL-2.0-or-later; bundled offline')
catalog['libraries'] = [item for item in catalog['libraries'] if item['module']!='pj_numeric']+[entry]
catalog['sha256'] = hashlib.sha256(archive.read_bytes()).hexdigest()
catalog_path.write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n', encoding='utf-8')
print('pj_numeric bundled;',len(original),'third-party entries preserved;',catalog['sha256'])
