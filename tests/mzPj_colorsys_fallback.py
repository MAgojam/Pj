"""Exercise the real bundled mpmath/SymPy imports with colorsys unavailable."""
from pathlib import Path
import base64
import importlib.abc
import json
import os
import sys
import tempfile
import unittest
import types

ROOT = Path(__file__).resolve().parents[1]
SOURCE = (ROOT / 'inst/python/mzPj_libraries.py').read_text(encoding='utf-8')
FALLBACK = (ROOT / 'inst/python/mzPj_colorsys.py').read_text(encoding='utf-8')
try:
    import colorsys
except ModuleNotFoundError as error:
    if error.name != 'colorsys':
        raise
    # The macOS jamovi interpreter itself may omit colorsys. Supply a reference
    # module only in this test process, then exercise removal with the blocker.
    colorsys = types.ModuleType('colorsys')
    exec(compile(FALLBACK, 'CPython-3.11.9/colorsys.py', 'exec'), colorsys.__dict__)
    sys.modules['colorsys'] = colorsys


class BlockColorsys(importlib.abc.MetaPathFinder):
    dependency = 'colorsys'
    def find_spec(self, fullname, path=None, target=None):
        if fullname == 'colorsys':
            raise ModuleNotFoundError('simulated missing ' + self.dependency, name=self.dependency)


class ColorsysFallback(unittest.TestCase):
    def namespace(self):
        ns = {'_pj_colorsys_fallback_source': FALLBACK}
        exec(compile(SOURCE, 'mzPj_libraries.py', 'exec'), ns)
        return ns

    def test_existing_stdlib_is_preserved(self):
        ns = self.namespace()
        ns['_pj_colorsys_fallback_source'] = ''
        self.assertIs(ns['_pj_ensure_colorsys'](), colorsys)

    def test_full_stdlib_contract(self):
        blocker = BlockColorsys()
        saved = sys.modules.pop('colorsys')
        sys.meta_path.insert(0, blocker)
        try:
            replacement = self.namespace()['_pj_ensure_colorsys']()
            for name in ('rgb_to_hsv', 'hsv_to_rgb', 'rgb_to_hls', 'hls_to_rgb', 'rgb_to_yiq', 'yiq_to_rgb'):
                for values in ((0., 0., 0.), (1., 1., 1.), (.13, .37, .91), (.5, .9, .2)):
                    self.assertEqual(getattr(replacement, name)(*values), getattr(colorsys, name)(*values))
            self.assertIs(sys.modules['colorsys'], replacement)
        finally:
            sys.meta_path.remove(blocker)
            sys.modules['colorsys'] = saved

    def test_transitive_import_error_is_not_hidden(self):
        blocker = BlockColorsys()
        blocker.dependency = 'another_missing_dependency'
        saved = sys.modules.pop('colorsys')
        sys.meta_path.insert(0, blocker)
        try:
            with self.assertRaises(ModuleNotFoundError) as caught:
                self.namespace()['_pj_ensure_colorsys']()
            self.assertEqual(caught.exception.name, blocker.dependency)
            self.assertNotIn('colorsys', sys.modules)
        finally:
            sys.meta_path.remove(blocker)
            sys.modules['colorsys'] = saved

    def test_actual_bundled_libraries(self):
        catalog = json.loads((ROOT / 'inst/extdata/mzPj_python_libraries.json').read_text())
        archive = ROOT / 'inst/extdata' / catalog['archive']
        saved_env = {key: os.environ.get(key) for key in ('LOCALAPPDATA', 'XDG_CACHE_HOME')}
        blocker = BlockColorsys()
        saved = sys.modules.pop('colorsys')
        sys.meta_path.insert(0, blocker)
        ns = self.namespace()
        try:
            with tempfile.TemporaryDirectory() as cache:
                os.environ['LOCALAPPDATA'] = os.environ['XDG_CACHE_HOME'] = cache
                ready = ns['_pj_library_bootstrap'](catalog, base64.b64encode(archive.read_bytes()).decode())
                ns['_pj_library_catalog'], ns['_pj_library_path'] = catalog, ready['path']
                mpmath = ns['mzpjUseLibrary']('mpmath')
                self.assertAlmostEqual(float(mpmath.sqrt(2))**2, 2, places=14)
                sympy = ns['mzpjUseLibrary']('sympy')
                self.assertEqual(sympy.simplify('(x+1)**2-x**2-2*x'), 1)
        finally:
            for finder in (blocker, ns['_pj_library_finder']):
                if finder in sys.meta_path:
                    sys.meta_path.remove(finder)
            for name in list(sys.modules):
                if name.split('.')[0] in ('sympy', 'mpmath'):
                    del sys.modules[name]
            sys.modules['colorsys'] = saved
            for key, value in saved_env.items():
                if value is None:
                    os.environ.pop(key, None)
                else:
                    os.environ[key] = value


if __name__ == '__main__':
    unittest.main()
