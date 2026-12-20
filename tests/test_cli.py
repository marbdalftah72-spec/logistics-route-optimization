import unittest, io, contextlib, json, tempfile, os
from logistics_route_opt.cli import main
from logistics_route_opt.persistence import save_problem
from logistics_route_opt import Location, Vehicle, Order
def run(argv):
    buf=io.StringIO()
    with contextlib.redirect_stdout(buf): rc=main(argv)
    return rc,buf.getvalue()
class TestCLI(unittest.TestCase):
    def test_demo_text(self):
        rc,out=run(["demo","--orders","6","--vehicles","2"]); self.assertEqual(rc,0); self.assertIn("Total",out)
    def test_demo_json(self):
        rc,out=run(["demo","--format","json"]); self.assertIn("kpis",json.loads(out))
    def test_demo_csv(self):
        rc,out=run(["demo","--format","csv"]); self.assertTrue(out.startswith("vehicle_id"))
    def test_demo_cluster(self):
        rc,out=run(["demo","--strategy","cluster"]); self.assertEqual(rc,0)
    def test_what_if(self):
        rc,out=run(["what-if"]); self.assertEqual(rc,0); self.assertTrue(json.loads(out))
    def test_solve_file(self):
        with tempfile.TemporaryDirectory() as td:
            p=os.path.join(td,"p.json")
            save_problem(p,Location("depot",30,31),[Vehicle("v1",100)],
                         [Order("o1",Location("c1",30.1,31.1),demand=5)])
            rc,out=run(["solve",p]); self.assertEqual(rc,0); self.assertIn("o1",out)
if __name__=="__main__": unittest.main()
