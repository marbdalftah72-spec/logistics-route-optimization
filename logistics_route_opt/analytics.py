from .utils import safe_div, pct
from .costing import co2_kg, fuel_litres
def kpis(plan, vehicles=None, total_orders=None):
    total_orders = total_orders if total_orders is not None else plan.served+len(plan.unassigned)
    caps={v.id:v.capacity for v in vehicles} if vehicles else {}
    utils=[safe_div(r.load,caps[r.vehicle_id]) for r in plan.routes if r.vehicle_id in caps]
    return {
      "routes":len(plan.routes),"served":plan.served,"unassigned":len(plan.unassigned),
      "service_rate_pct":pct(plan.served,total_orders),
      "total_distance_km":plan.total_distance_km,"total_cost":plan.total_cost,
      "avg_distance_per_route":round(safe_div(plan.total_distance_km,len(plan.routes)),3),
      "avg_stops_per_route":round(safe_div(plan.served,len(plan.routes)),3),
      "avg_capacity_utilisation":round(safe_div(sum(utils),len(utils)),4) if utils else None,
      "fuel_litres":round(fuel_litres(plan.total_distance_km),3),
      "co2_kg":co2_kg(plan.total_distance_km),
      "cost_per_order":round(safe_div(plan.total_cost,plan.served),4),
    }
def compare(plan_a, plan_b):
    return {"distance_delta_km":round(plan_b.total_distance_km-plan_a.total_distance_km,4),
            "cost_delta":round(plan_b.total_cost-plan_a.total_cost,4),
            "served_delta":plan_b.served-plan_a.served,
            "better":"b" if plan_b.total_cost<plan_a.total_cost else "a" if plan_a.total_cost<plan_b.total_cost else "tie"}
def route_ranking(plan): return sorted(plan.routes, key=lambda r:-r.distance_km)
