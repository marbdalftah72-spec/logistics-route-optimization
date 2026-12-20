import unittest, json, tempfile, os
from logistics_route_opt import Location, Vehicle, Order, demo_problem
from logistics_route_opt.capacity import route_load, fits, remaining, utilisation, first_fit_decreasing, check
from logistics_route_opt.exceptions import CapacityError, ValidationError
from logistics_route_opt.scheduling import schedule_route, total_lateness, is_on_time
from logistics_route_opt.costing import route_cost, fuel_litres, co2_kg
from logistics_route_opt.clustering import sweep, kmeans_locations
from logistics_route_opt.analytics import kpis, compare
from logistics_route_opt.reporting import text_report, json_report, csv_report
from logistics_route_opt.persistence import save_problem, load_problem, save_plan, load_plan
from logistics_route_opt.simulation import traffic_factor, what_if, demand_surge
from logistics_route_opt.validation import validate_problem
from logistics_route_opt.utils import minutes_to_hhmm, hhmm_to_minutes, pct, chunks
D=Location("depot",30.0,31.0); V=Vehicle("v1",50)
def os_(n=4): return [Order(f"o{i}",Location(f"c{i}",30+0.05*i,31.0),demand=10) for i in range(n)]
class TestCapacity(unittest.TestCase):
    def test_load(self): self.assertEqual(route_load(os_()),40)
    def test_fits(self): self.assertTrue(fits(V,os_())); self.assertFalse(fits(V,os_(6)))
    def test_remaining(self): self.assertEqual(remaining(V,os_()),10)
    def test_utilisation(self): self.assertAlmostEqual(utilisation(V,os_()),0.8)
    def test_check_raises(self):
        with self.assertRaises(CapacityError): check(V,os_(6))
    def test_ffd(self):
        bins,un=first_fit_decreasing(os_(6),[V,Vehicle("v2",50)]); self.assertEqual(sum(len(b) for b in bins.values()),6); self.assertEqual(un,[])
class TestSchedulingCosting(unittest.TestCase):
    def test_schedule(self):
        stops,dist,dur=schedule_route(D,V,os_(3)); self.assertEqual(len(stops),3); self.assertGreater(dist,0); self.assertGreater(dur,0)
    def test_late(self):
        o=[Order("o1",Location("c",31,32),window_start=480,window_end=481)]
        stops,_,_=schedule_route(D,V,o); self.assertGreater(total_lateness(stops),0); self.assertFalse(is_on_time(stops))
    def test_wait_early(self):
        o=[Order("o1",Location("c",30.01,31),window_start=900,window_end=1000)]
        stops,_,_=schedule_route(D,V,o); self.assertEqual(stops[0].eta_minute,900)
    def test_cost(self): self.assertGreater(route_cost(V,100,60),V.fixed_cost)
    def test_cost_unused(self): self.assertEqual(route_cost(V,100,used=False),0)
    def test_fuel_co2(self): self.assertEqual(fuel_litres(100),12); self.assertGreater(co2_kg(100),0)
class TestClusterAnalyticsReport(unittest.TestCase):
    def test_sweep(self):
        g=sweep(D,os_(6),3); self.assertEqual(sum(len(x) for x in g),6)
    def test_kmeans(self):
        g=kmeans_locations(os_(6),2); self.assertEqual(sum(len(x) for x in g),6)
    def test_kpis(self):
        api=demo_problem(9,2); plan=api.optimize(); k=api.kpis(plan)
        self.assertIn("co2_kg",k); self.assertEqual(k["served"]+k["unassigned"],9)
    def test_compare(self):
        api=demo_problem(6,2); a=api.optimize(); self.assertEqual(compare(a,a)["better"],"tie")
    def test_reports(self):
        api=demo_problem(6,2); plan=api.optimize()
        self.assertIn("Vehicle",text_report(plan)); self.assertIn("kpis",json.loads(json_report(plan)))
        self.assertTrue(csv_report(plan).startswith("vehicle_id"))
    def test_api_formats(self):
        api=demo_problem(6,2); api.optimize()
        for f in ("text","json","csv"): self.assertTrue(api.report(fmt=f))
    def test_compare_strategies(self):
        r=demo_problem(8,2).compare_strategies(); self.assertIn("comparison",r)
class TestPersistenceSimValidation(unittest.TestCase):
    def test_problem_roundtrip(self):
        with tempfile.TemporaryDirectory() as td:
            p=os.path.join(td,"p.json"); save_problem(p,D,[V],os_(3))
            d,v,o=load_problem(p); self.assertEqual(d.id,"depot"); self.assertEqual(len(o),3)
    def test_plan_roundtrip(self):
        api=demo_problem(6,2); plan=api.optimize()
        with tempfile.TemporaryDirectory() as td:
            p=os.path.join(td,"plan.json"); save_plan(p,plan); q=load_plan(p)
            self.assertEqual(q.served,plan.served)
    def test_traffic(self): self.assertGreater(traffic_factor(8),traffic_factor(3))
    def test_what_if(self):
        api=demo_problem(6,2); r=api.what_if(); self.assertEqual(len(r),3)
    def test_surge(self): self.assertEqual(demand_surge(os_(1),2)[0].demand,20)
    def test_validate_dup(self):
        with self.assertRaises(ValidationError): validate_problem(D,[V],[os_(1)[0],os_(1)[0]])
    def test_validate_oversize(self):
        with self.assertRaises(ValidationError): validate_problem(D,[V],[Order("big",D,demand=999)])
    def test_utils(self):
        self.assertEqual(minutes_to_hhmm(570),"09:30"); self.assertEqual(hhmm_to_minutes("09:30"),570)
        self.assertEqual(pct(1,4),25.0); self.assertEqual(len(list(chunks([1,2,3],2))),2)
    def test_remove_order(self):
        api=demo_problem(3,1); self.assertTrue(api.remove_order("o1"))
        with self.assertRaises(Exception): api.remove_order("nope")
if __name__=="__main__": unittest.main()
