import importlib.util,pathlib,tempfile,unittest,zipfile
ROOT=pathlib.Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('finalizer',ROOT/'.github/scripts/finalize-jmo.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
class Packaging(unittest.TestCase):
    def fixture(self,path,different=False):
        with zipfile.ZipFile(path,'w') as z:
            z.writestr('Pj/data/example.omv',b'OMV')
            z.writestr('Pj/R/Pj/data/example.omv',b'other' if different else b'OMV')
            z.writestr('Pj/R/Pj/python/native.so',b'unchanged binary')
    def test_remove_only_identical_copy_and_keep_binary(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/'test.jmo';self.fixture(p)
            self.assertEqual(len(module.finalize(p)['removedIdenticalCopies']),1)
            with zipfile.ZipFile(p) as z:self.assertEqual(z.read('Pj/R/Pj/python/native.so'),b'unchanged binary')
            before=p.read_bytes();self.assertEqual(module.finalize(p)['removedIdenticalCopies'],[])
            self.assertEqual(before,p.read_bytes())
    def test_mismatch_aborts_without_modifying_archive(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/'test.jmo';self.fixture(p,True);before=p.read_bytes()
            with self.assertRaises(ValueError):module.finalize(p)
            self.assertEqual(p.read_bytes(),before)
if __name__=='__main__':unittest.main()
