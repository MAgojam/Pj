"""Attiva il bundle reale nei test Python che non avviano il servizio R."""
import base64
import json
import os
from pathlib import Path
import tempfile

_temporary = None
_namespace = None


def use_library(name):
    global _temporary, _namespace
    if _namespace is None:
        root = Path(__file__).resolve().parents[1]
        _namespace = dict(_pj_native_catalog=json.loads((root/'inst/extdata/mzPj_native_libraries.json').read_text()),
                          _pj_module_python_path=str(root/'inst/python'))
        exec((root/'inst/python/mzPj_libraries.py').read_text(encoding='utf-8'),_namespace)
        catalog = json.loads((root/'inst/extdata/mzPj_python_libraries.json').read_text())
        _temporary = tempfile.TemporaryDirectory(prefix='pj-numeric-test-')
        key = 'LOCALAPPDATA' if os.name == 'nt' else 'XDG_CACHE_HOME'
        old = os.environ.get(key)
        os.environ[key] = _temporary.name
        try:
            cache = _namespace['_pj_library_bootstrap'](catalog,base64.b64encode(
                (root/'inst/extdata/mzPj_python_libraries.zip').read_bytes()).decode())
        finally:
            if old is None:
                os.environ.pop(key,None)
            else:
                os.environ[key] = old
        _namespace['_pj_library_catalog'] = catalog
        _namespace['_pj_library_path'] = cache['path']
    return _namespace['mzpjUseLibrary'](name)
