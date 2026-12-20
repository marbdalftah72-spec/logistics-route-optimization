import math
from .geo import centroid, haversine_km, bearing_deg
def sweep(depot, orders, k):
    if k<=0: raise ValueError("k must be > 0")
    ordered=sorted(orders, key=lambda o: bearing_deg(depot,o.location))
    groups=[[] for _ in range(k)]
    # contiguous angular sectors, balanced by count
    for idx,o in enumerate(ordered):
        groups[min(k-1, idx*k//max(1,len(ordered)))].append(o)
    return groups
def assign_to_centroids(orders, centroids):
    groups=[[] for _ in centroids]
    for o in orders:
        i=min(range(len(centroids)), key=lambda j: haversine_km(o.location,centroids[j]))
        groups[i].append(o)
    return groups
def kmeans_locations(orders, k, iterations=20):
    if not orders: return []
    k=min(k,len(orders)); cents=[orders[i*len(orders)//k].location for i in range(k)]
    groups=[]
    for _ in range(iterations):
        groups=assign_to_centroids(orders,cents)
        new=[]
        for g,c in zip(groups,cents):
            new.append(centroid([o.location for o in g]) if g else c)
        if all(haversine_km(a,b)<1e-9 for a,b in zip(cents,new)): cents=new; break
        cents=new
    return assign_to_centroids(orders,cents)
