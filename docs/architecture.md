# Architecture

Models -> validation -> solver (capacity bins / clustering) -> optimizer (NN+2-opt+Or-opt) -> scheduling -> costing -> analytics/reporting. API facade and CLI sit on top; persistence is JSON.

## Design notes
- Deterministic heuristics: same input gives same plan (demo uses a fixed seed).
- Unassigned orders are always reported explicitly, never silently dropped.
- Capacity, max-stops and max-route-distance constraints are enforced in the solver.
- Time windows: vehicles wait if early; lateness is measured and penalised in costing.
- All distances are great-circle (haversine) kilometres; speeds are km/h.
- Costs combine fixed vehicle cost, per-km cost, driver time and lateness penalty.
- CO2/fuel estimates use configurable litres-per-100km defaults.
- Persistence is plain JSON so problems/plans can be diffed and versioned.
- The API facade is in-process and network-free, suitable for embedding or wrapping in HTTP.
