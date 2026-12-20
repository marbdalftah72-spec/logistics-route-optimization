from .solver import solve
def traffic_factor(hour):
    if 7<=hour<10 or 16<=hour<19: return 1.6
    if 10<=hour<16: return 1.25
    if 19<=hour<23: return 1.1
    return 1.0
def what_if(depot, vehicles, orders, factors=(1.0,1.25,1.6)):
    out={}
    for f in factors:
        plan=solve(depot,vehicles,orders,traffic_factor=f)
        out[f]={"distance_km":plan.total_distance_km,"cost":plan.total_cost,"served":plan.served,
                "duration_minutes":round(sum(r.duration_minutes for r in plan.routes),2)}
    return out
def demand_surge(orders, multiplier):
    from dataclasses import replace
    return [replace(o, demand=o.demand*multiplier) for o in orders]
