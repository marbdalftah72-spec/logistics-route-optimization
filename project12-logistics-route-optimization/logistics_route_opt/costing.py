def route_cost(vehicle, distance_km, duration_minutes=0.0, late_minutes=0.0,
               driver_cost_per_hour=20.0, late_penalty_per_minute=2.0, used=True):
    if not used: return 0.0
    return round(vehicle.fixed_cost + distance_km*vehicle.cost_per_km
                 + duration_minutes/60*driver_cost_per_hour
                 + late_minutes*late_penalty_per_minute,4)
def fuel_litres(distance_km, litres_per_100km=12.0): return distance_km*litres_per_100km/100
def co2_kg(distance_km, kg_per_litre=2.68, litres_per_100km=12.0):
    return round(fuel_litres(distance_km,litres_per_100km)*kg_per_litre,3)
def cost_per_order(plan):
    from .utils import safe_div; return round(safe_div(plan.total_cost, plan.served),4)
