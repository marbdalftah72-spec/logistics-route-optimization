import json, csv, io
from .analytics import kpis
from .utils import minutes_to_hhmm
def text_report(plan, vehicles=None):
    k=kpis(plan,vehicles); lines=["Logistics Route Plan","="*40]
    for r in plan.routes:
        lines.append(f"Vehicle {r.vehicle_id}: {r.stop_count} stops, {r.distance_km:.2f} km, load {r.load:g}, cost {r.cost:.2f}")
        for s in r.stops:
            late=f" LATE {s.late_minutes:g}m" if s.late_minutes else ""
            lines.append(f"  {s.order_id} @ {minutes_to_hhmm(s.eta_minute or 0)}{late}")
    if plan.unassigned: lines.append(f"Unassigned: {', '.join(plan.unassigned)}")
    lines.append("-"*40)
    lines.append(f"Total: {k['total_distance_km']:.2f} km, cost {k['total_cost']:.2f}, served {k['served']}, CO2 {k['co2_kg']} kg")
    return "\n".join(lines)
def json_report(plan, vehicles=None):
    return json.dumps({"kpis":kpis(plan,vehicles),"plan":plan.to_dict()},indent=2)
def csv_report(plan):
    buf=io.StringIO(); wr=csv.writer(buf)
    wr.writerow(["vehicle_id","order_id","eta_minute","late_minutes","route_distance_km","route_cost"])
    for r in plan.routes:
        for s in r.stops: wr.writerow([r.vehicle_id,s.order_id,s.eta_minute,s.late_minutes,r.distance_km,r.cost])
    return buf.getvalue()
