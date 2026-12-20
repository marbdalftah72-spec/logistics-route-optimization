from .models import Location, Vehicle, Order
from .solver import solve, solve_single_tsp
from .reporting import text_report, json_report, csv_report
from .analytics import kpis, compare
from .simulation import what_if
from .validation import validate_problem
from .exceptions import NotFoundError
class LogisticsAPI:
    """API-like facade over the subsystems (in-process, no network)."""
    def __init__(self):
        self.depot=None; self.vehicles=[]; self.orders=[]; self.last_plan=None
    def add_depot(self, location): self.depot=location; return location
    def add_vehicle(self, vehicle): self.vehicles.append(vehicle); return vehicle
    def add_order(self, order): self.orders.append(order); return order
    def remove_order(self, oid):
        before=len(self.orders); self.orders=[o for o in self.orders if o.id!=oid]
        if len(self.orders)==before: raise NotFoundError(oid)
        return True
    def validate(self): return validate_problem(self.depot,self.vehicles,self.orders)
    def optimize(self, strategy="savings", traffic_factor=1.0):
        self.last_plan=solve(self.depot,self.vehicles,self.orders,traffic_factor=traffic_factor,strategy=strategy)
        return self.last_plan
    def tsp(self): return solve_single_tsp(self.depot,self.orders)
    def report(self, plan=None, fmt="text"):
        plan=plan or self.last_plan or self.optimize()
        return {"text":lambda:text_report(plan,self.vehicles),
                "json":lambda:json_report(plan,self.vehicles),
                "csv":lambda:csv_report(plan)}[fmt]()
    def kpis(self, plan=None): return kpis(plan or self.last_plan or self.optimize(), self.vehicles, len(self.orders))
    def what_if(self, factors=(1.0,1.25,1.6)): return what_if(self.depot,self.vehicles,self.orders,factors)
    def compare_strategies(self):
        a=solve(self.depot,self.vehicles,self.orders,strategy="savings")
        b=solve(self.depot,self.vehicles,self.orders,strategy="cluster")
        return {"savings":kpis(a,self.vehicles,len(self.orders)),
                "cluster":kpis(b,self.vehicles,len(self.orders)),"comparison":compare(a,b)}
def demo_problem(n_orders=12, n_vehicles=3, seed=7):
    import random; rng=random.Random(seed)
    api=LogisticsAPI(); api.add_depot(Location("depot",30.05,31.25,"Central Depot"))
    for i in range(n_vehicles): api.add_vehicle(Vehicle(f"v{i+1}",capacity=60,speed_kmh=40))
    for i in range(n_orders):
        api.add_order(Order(f"o{i+1}",Location(f"c{i+1}",30.05+rng.uniform(-.25,.25),31.25+rng.uniform(-.25,.25)),
                            demand=rng.choice([5,10,15]),service_minutes=10,
                            window_start=480,window_end=1080))
    return api
