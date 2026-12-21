# Logistics Route Optimization

A runnable, Python-stdlib-only platform for vehicle routing:
TSP improvement (2-opt / Or-opt), capacitated VRP construction
(Clarke-Wright savings, nearest-neighbour, sweep clustering), time-window
scheduling, capacity checks, costing, traffic simulation, analytics,
persistence, reporting, a CLI and an API-like facade.

## Quick start
```bash
python -m logistics_route_opt.cli demo
python -m logistics_route_opt.cli demo --format json
python -m logistics_route_opt.cli demo --vehicles 3 --orders 12
python -m unittest discover -s tests -v
```

## Example (API)
```python
from logistics_route_opt import LogisticsAPI, Location, Vehicle, Order
api = LogisticsAPI()
api.add_depot(Location("depot", 30.05, 31.25))
api.add_vehicle(Vehicle("v1", capacity=100))
api.add_order(Order("o1", Location("c1", 30.10, 31.30), demand=10))
plan = api.optimize()
print(api.report(plan))
```

## Subsystems
| Module | Role |
|---|---|
| models | Location/Vehicle/Order/Route/Plan dataclasses |
| geo | haversine, distance matrix, bearing, centroid |
| validation | input validation with typed errors |
| optimizer | nearest-neighbour, 2-opt, Or-opt, savings |
| solver | capacitated VRP orchestration |
| clustering | sweep + centroid assignment |
| scheduling | time windows, ETA, lateness |
| capacity | load / bin checks |
| costing | fuel, driver, vehicle, penalty costs |
| simulation | traffic factors, what-if scenarios |
| analytics | KPIs, utilisation, comparisons |
| reporting | text / JSON / CSV reports |
| persistence | JSON save/load of plans & problems |
| api | LogisticsAPI facade |
| cli | argparse command line |

See `docs/` for architecture, algorithms, and API reference. MIT licensed.


---

## 🖼️ Project Snapshot

![Logistics Route Optimization cover](https://capsule-render.vercel.app/api?type=waving&color=0:ff9966,100:ff5e62&height=160&section=header&text=Logistics%20Route%20Optimization&fontSize=38&fontColor=ffffff&animation=fadeIn)

![Logistics Route Optimization repository card](https://github-readme-stats.vercel.app/api/pin/?username=marbdalftah72-spec&repo=logistics-route-optimization&theme=tokyonight&hide_border=true)

[🌐 Portfolio](https://marbdalftah72-spec.github.io/portfolio/) · [🐙 GitHub Profile](https://github.com/marbdalftah72-spec)
