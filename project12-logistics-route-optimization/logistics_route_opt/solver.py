from .models import Route, Plan
from .validation import validate_problem
from .capacity import first_fit_decreasing, route_load
from .optimizer import nearest_neighbour, improve, savings_pairs
from .scheduling import schedule_route, total_lateness
from .costing import route_cost
from .geo import tour_distance

def _build_route(depot, vehicle, orders, traffic_factor=1.0):
    ordered=improve(depot, nearest_neighbour(depot, orders)) if orders else []
    stops, dist, dur = schedule_route(depot, vehicle, ordered, traffic_factor)
    late=total_lateness(stops)
    return Route(vehicle_id=vehicle.id, order_ids=[o.id for o in ordered],
                 distance_km=dist, load=route_load(ordered), duration_minutes=dur,
                 cost=route_cost(vehicle,dist,dur,late,used=bool(ordered)), stops=stops)

def solve(depot, vehicles, orders, traffic_factor=1.0, strategy="savings"):
    validate_problem(depot, vehicles, orders)
    orders=list(orders)
    if strategy=="cluster":
        from .clustering import kmeans_locations
        groups=kmeans_locations(orders, len(vehicles))
        routes=[]; un=[]
        for v,g in zip(vehicles,groups):
            # respect capacity: overflow to unassigned, largest demand first kept simple
            kept=[]; load=0
            for o in g:
                if load+o.demand<=v.capacity and (v.max_stops is None or len(kept)<v.max_stops):
                    kept.append(o); load+=o.demand
                else: un.append(o.id)
            if kept: routes.append(_build_route(depot,v,kept,traffic_factor))
        # try place unassigned into any route with room (re-solve bins fallback)
        return Plan(routes=routes, unassigned=un)
    # default: capacity-aware bin assignment then TSP improvement per vehicle.
    # Order bins by savings proximity: sort orders by priority desc, demand desc for FFD inside.
    bins, unassigned = first_fit_decreasing(orders, vehicles)
    routes=[]
    for v in vehicles:
        if bins[v.id]:
            r=_build_route(depot,v,bins[v.id],traffic_factor)
            if v.max_route_km is not None and r.distance_km>v.max_route_km:
                # drop farthest orders until within limit (documented heuristic)
                kept=list(bins[v.id])
                while kept and r.distance_km>v.max_route_km:
                    far=max(kept, key=lambda o: tour_distance(depot,[o.location]))
                    kept.remove(far); unassigned.append(far)
                    r=_build_route(depot,v,kept,traffic_factor) if kept else r
                if not kept: continue
            routes.append(r)
    return Plan(routes=routes, unassigned=[o.id for o in unassigned])

def solve_single_tsp(depot, orders):
    ordered=improve(depot, nearest_neighbour(depot, list(orders)))
    return ordered, round(tour_distance(depot,[o.location for o in ordered]),4)
