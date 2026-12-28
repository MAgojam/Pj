"""Contratti portabili e riferimenti indipendenti; i pacchetti esterni sono opzionali."""
import math
import unittest
import zipfile
from pathlib import Path
from mzPj_numeric_support import use_library

p = use_library('pj_numeric')


class NumericTests(unittest.TestCase):
    def test_bundled_source_matches_editable_source(self):
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root/'inst/extdata/mzPj_python_libraries.zip') as archive:
            for name in ('__init__.py','LICENSE.txt'):
                self.assertEqual(archive.read('pj_numeric/'+name),
                                 (root/'inst/python/pj_numeric'/name).read_bytes())

    def test_scalars_missing_and_rank(self):
        self.assertTrue(math.isnan(p.numeric([None])[0]))
        for value in (True, '1', math.inf):
            with self.assertRaises((ValueError,TypeError)):
                p.numeric([value])
        self.assertEqual(p.rankdata([3,1,1]),[3,1.5,1.5])
        self.assertEqual(p.rankdata([3,1,1],'ordinal'),[3,1,2])
        self.assertEqual(p.rankdata([3,1,1],'dense'),[2,1,1])
        self.assertEqual(p.quantile([1,2,4,8],.5),3)
        self.assertEqual(p.variance([1,2,3]),1)
        self.assertAlmostEqual(p.median_abs_deviation([1,2,8],'normal'),1.482602218505602)

    def test_known_distribution_values_and_context(self):
        self.assertAlmostEqual(p.normal_ppf(.975),1.959963984540054,14)
        self.assertAlmostEqual(p.student_ppf(.975,10),2.2281388519649385,10)
        self.assertAlmostEqual(p.student_sf(1,1),.25,14)
        self.assertAlmostEqual(p.chi2_sf(5.991464547107979,2),.05,13)
        self.assertAlmostEqual(p.f_sf(4.9646027437307145,1,10),.05,11)
        self.assertEqual(p.student_ppf(0,5),-math.inf)
        self.assertEqual(p.student_ppf(1,5),math.inf)
        self.assertEqual(p.normal_sf(math.inf),0)
        mp = use_library('mpmath')
        old = mp.mp.dps
        p.hedges_correction(20)
        self.assertEqual(mp.mp.dps,old)
        for df in (0,-1,math.inf,True):
            with self.assertRaises(ValueError):
                p.student_ppf(.95,df)

    def test_native_acceleration_matches_portable_fallback(self):
        try:
            native = use_library('pj_stats_rust')
        except RuntimeError as error:
            if 'no compatible Pj native build' not in str(error):
                raise
            self.skipTest('No native artifact for this test platform; pure implementation is tested.')
        previous = p._native_backend
        p._native_backend = None
        functions = [(p.student_sf,(x,df)) for x in (-5.,0.,1.3,25.) for df in (1.,5.,100.)]
        functions += [(p.student_ppf,(prob,df)) for prob in (.025,.975,.9999) for df in (1.,5.,100.)]
        functions += [(p.chi2_sf,(x,df)) for x in (.1,20.,200.) for df in (1.,5.,100.)]
        functions += [(p.f_sf,(x,5.,20.)) for x in (.01,1.,25.)]
        expected = [function(*args) for function,args in functions]
        try:
            p._use_native_backend(native)
            for (function,args),value in zip(functions,expected):
                self.assertTrue(math.isclose(function(*args),value,rel_tol=1e-9,abs_tol=1e-12))
        finally:
            p._native_backend = previous

    def test_ols_and_rank_failure(self):
        x = [[1.,i] for i in range(10)]
        y = [2+3*i+(-1)**i for i in range(10)]
        fit = p.ols(x,y)
        self.assertAlmostEqual(fit['beta'][0],2.2727272727272725)
        self.assertAlmostEqual(fit['beta'][1],2.9393939393939394)
        self.assertEqual(len(fit['factor']),2)
        self.assertLess(fit['condition_number'],20)
        robust = p.ols(x,y,'HC3')
        self.assertEqual(len(robust['factor']),2)
        with self.assertRaisesRegex(ValueError,'rank-deficient'):
            p.ols([[1,i,2*i] for i in range(10)],y)
        with self.assertRaises(ValueError):
            p.ols([[1,2],[1,3]],[1,2])

    def test_scipy_references_when_available(self):
        try:
            from scipy import stats
        except ModuleNotFoundError as error:
            if error.name not in ('numpy','scipy'):
                raise
            self.skipTest('Independent SciPy references unavailable; portable contracts still run.')
        for df in (.5,1,2,5,30,200,10000):
            for value in (-12,-2,0,1.3,25):
                self.assertTrue(math.isclose(p.student_sf(value,df),stats.t.sf(value,df),rel_tol=2e-12,abs_tol=1e-14))
            for probability in (.000001,.025,.5,.975,.999999):
                self.assertTrue(math.isclose(p.student_ppf(probability,df),stats.t.ppf(probability,df),rel_tol=1e-9,abs_tol=1e-10))
            for value in (.001,.5,20,200):
                self.assertTrue(math.isclose(p.chi2_sf(value,df),stats.chi2.sf(value,df),rel_tol=2e-12,abs_tol=1e-14))
                self.assertTrue(math.isclose(p.f_sf(value,df,17),stats.f.sf(value,df,17),rel_tol=2e-12,abs_tol=1e-14))


if __name__ == '__main__':
    unittest.main()
