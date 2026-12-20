import math
from .utils import safe_div
EARTH_KM=6371.0088
def haversine_km(a,b):
    p1,p2=math.radians(a.lat),math.radians(b.lat)
    dp=math.radians(b.lat-a.lat); dl=math.radians(b.lon-a.lon)
    h=math.sin(dp/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    return 2*EARTH_KM*math.asin(min(1,math.sqrt(h)))
def manhattan_km(a,b): return abs(a.lat-b.lat)*111.0+abs(a.lon-b.lon)*85.0
def bearing_deg(a,b):
    y=math.sin(math.radians(b.lon-a.lon))*math.cos(math.radians(b.lat))
    x=math.cos(math.radians(a.lat))*math.sin(math.radians(b.lat))-math.sin(math.radians(a.lat))*math.cos(math.radians(b.lat))*math.cos(math.radians(b.lon-a.lon))
    return (math.degrees(math.atan2(y,x))+360)%360
def centroid(locations):
    locs=list(locations)
    if not locs: raise ValueError("centroid of empty")
    from .models import Location
    return Location("centroid", sum(l.lat for l in locs)/len(locs), sum(l.lon for l in locs)/len(locs))
def distance_matrix(locations, fn=haversine_km):
    locs=list(locations); return [[0.0 if i==j else fn(a,b) for j,b in enumerate(locs)] for i,a in enumerate(locs)]
def tour_distance(depot, locations, fn=haversine_km):
    pts=[depot]+list(locations)+[depot]
    return sum(fn(a,b) for a,b in zip(pts,pts[1:]))
def nearest(location, candidates, fn=haversine_km):
    cands=[c for c in candidates if c.id!=location.id]
    return min(cands, key=lambda c: fn(location,c)) if cands else None
def travel_minutes(distance_km, speed_kmh): return safe_div(distance_km,speed_kmh)*60
