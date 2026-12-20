from .exceptions import CapacityError
def route_load(orders): return sum(o.demand for o in orders)
def fits(vehicle, orders): return route_load(orders) <= vehicle.capacity + 1e-9
def remaining(vehicle, orders): return vehicle.capacity - route_load(orders)
def utilisation(vehicle, orders):
    from .utils import safe_div; return safe_div(route_load(orders), vehicle.capacity)
def check(vehicle, orders):
    if not fits(vehicle, orders): raise CapacityError(f"vehicle {vehicle.id} overloaded")
    if vehicle.max_stops is not None and len(list(orders))>vehicle.max_stops:
        raise CapacityError(f"vehicle {vehicle.id} too many stops")
    return True
def first_fit_decreasing(orders, vehicles):
    """Assign orders to vehicle bins; returns dict vehicle_id->[orders], unassigned list."""
    bins={v.id:[] for v in vehicles}; caps={v.id:v.capacity for v in vehicles}; un=[]
    for o in sorted(orders, key=lambda x:-x.demand):
        placed=False
        for v in vehicles:
            if route_load(bins[v.id])+o.demand<=caps[v.id] and (v.max_stops is None or len(bins[v.id])<v.max_stops):
                bins[v.id].append(o); placed=True; break
        if not placed: un.append(o)
    return bins, un
