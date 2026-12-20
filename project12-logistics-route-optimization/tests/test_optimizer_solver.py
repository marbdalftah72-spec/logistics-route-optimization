import unittest
from logistics_route_opt import Location, Vehicle, Order, LogisticsAPI, demo_problem
from logistics_route_opt.optimizer import nearest_neighbour, two_opt, or_opt, improve, savings_pairs, cheapest_insertion
from logistics_route_opt.geo import tour_distance
from logistics_route_opt.solver import solve, solve_single_tsp
D=Location("depot",30.0,31.0)
def orders(n=6): return [Order(f"o{i}",Location(f"c{i}",30+0.05*i,31+0.03*(i%3)),demand=10) for i in range(n)]
class TestOptimizer(unittest.TestCase):
    def test_nn_all(self): self.assertEqual(len(nearest_neighbour(D,orders())),6)
    def test_nn_empty(self): self.assertEqual(nearest_neighbour(D,[]),[])
    def test_two_opt_not_worse(self):
        o=orders(); self.assertLessEqual(tour_distance(D,[x.location for x in two_opt(D,o)]),tour_distance(D,[x.location for x in o])+1e-9)
    def test_or_opt_not_worse(self):
        o=orders(); self.assertLessEqual(tour_distance(D,[x.location for x in or_opt(D,o)]),tour_distance(D,[x.location for x in o])+1e-9)
    def test_improve_permutation(self):
        o=orders(); self.assertEqual(sorted(x.id for x in improve(D,o)),sorted(x.id for x in o))
    def test_savings_sorted(self):
        s=savings_pairs(D,orders(4)); self.assertEqual(s,sorted(s,reverse=True)); self.assertEqual(len(s),6)
    def test_insertion_all(self): self.assertEqual(len(cheapest_insertion(D,orders(5))),5)
    def test_tsp(self):
        route,d=solve_single_tsp(D,orders()); self.assertEqual(len(route),6); self.assertGreater(d,0)
class TestSolver(unittest.TestCase):
    def test_solve_serves_all(self):
        plan=solve(D,[Vehicle("v1",100),Vehicle("v2",100)],orders(6))
        self.assertEqual(plan.served,6); self.assertEqual(plan.unassigned,[])
    def test_capacity_unassigned(self):
        plan=solve(D,[Vehicle("v1",15)],orders(4))
        self.assertLess(plan.served,4); self.assertTrue(plan.unassigned)
    def test_cluster_strategy(self):
        plan=solve(D,[Vehicle("v1",100),Vehicle("v2",100)],orders(6),strategy="cluster")
        self.assertEqual(plan.served+len(plan.unassigned),6)
    def test_demo(self):
        api=demo_problem(12,3); plan=api.optimize(); self.assertEqual(plan.served+len(plan.unassigned),12)
    def test_max_stops(self):
        plan=solve(D,[Vehicle("v1",100,max_stops=2)],orders(4)); self.assertLessEqual(plan.routes[0].stop_count,2)
    def test_plan_totals(self):
        plan=solve(D,[Vehicle("v1",100)],orders(3)); self.assertGreater(plan.total_distance_km,0); self.assertGreater(plan.total_cost,0)
if __name__=="__main__": unittest.main()
