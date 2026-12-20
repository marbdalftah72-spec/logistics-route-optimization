from .geo import haversine_km, tour_distance
def nearest_neighbour(depot, orders):
    remaining=list(orders); route=[]; cur=depot
    while remaining:
        nxt=min(remaining, key=lambda o: haversine_km(cur,o.location))
        route.append(nxt); remaining.remove(nxt); cur=nxt.location
    return route
def two_opt(depot, orders, max_iter=1000):
    route=list(orders)
    if len(route)<3: return route
    best=tour_distance(depot,[o.location for o in route]); improved=True; it=0
    while improved and it<max_iter:
        improved=False; it+=1
        for i in range(len(route)-1):
            for j in range(i+1,len(route)):
                cand=route[:i]+list(reversed(route[i:j+1]))+route[j+1:]
                d=tour_distance(depot,[o.location for o in cand])
                if d<best-1e-9: route,best,improved=cand,d,True
    return route
def or_opt(depot, orders):
    route=list(orders); best=tour_distance(depot,[o.location for o in route]); improved=True
    while improved:
        improved=False
        for seg_len in (1,2,3):
            for i in range(len(route)-seg_len+1):
                seg=route[i:i+seg_len]; rest=route[:i]+route[i+seg_len:]
                for j in range(len(rest)+1):
                    cand=rest[:j]+seg+rest[j:]
                    d=tour_distance(depot,[o.location for o in cand])
                    if d<best-1e-9: route,best,improved=cand,d,True
    return route
def improve(depot, orders): return or_opt(depot, two_opt(depot, orders))
def savings_pairs(depot, orders):
    pairs=[]
    for i,a in enumerate(orders):
        for b in orders[i+1:]:
            s=haversine_km(depot,a.location)+haversine_km(depot,b.location)-haversine_km(a.location,b.location)
            pairs.append((s,a.id,b.id))
    return sorted(pairs, reverse=True)
def cheapest_insertion(depot, orders):
    orders=list(orders)
    if not orders: return []
    route=[orders.pop(0)]
    while orders:
        best=None
        for o in orders:
            for pos in range(len(route)+1):
                cand=route[:pos]+[o]+route[pos:]
                d=tour_distance(depot,[x.location for x in cand])
                if best is None or d<best[0]: best=(d,o,pos)
        _,o,pos=best; route.insert(pos,o); orders.remove(o)
    return route
