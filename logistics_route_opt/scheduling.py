from .geo import haversine_km, travel_minutes
from .models import Stop
def schedule_route(depot, vehicle, orders, traffic_factor=1.0):
    stops=[]; t=float(vehicle.start_minute); cur=depot; total_dist=0.0
    for o in orders:
        d=haversine_km(cur,o.location); total_dist+=d
        t+=travel_minutes(d,vehicle.speed_kmh)*traffic_factor
        late=0.0
        if o.window_start is not None and t<o.window_start: t=float(o.window_start)
        if o.window_end is not None and t>o.window_end: late=t-o.window_end
        stops.append(Stop(o.id,o.location.id,round(t,2),round(late,2)))
        t+=o.service_minutes; cur=o.location
    d=haversine_km(cur,depot); total_dist+=d
    t+=travel_minutes(d,vehicle.speed_kmh)*traffic_factor
    return stops, round(total_dist,4), round(t-vehicle.start_minute,2)
def total_lateness(stops): return sum(s.late_minutes for s in stops)
def is_on_time(stops): return total_lateness(stops)<=1e-9
