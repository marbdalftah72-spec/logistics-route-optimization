from dataclasses import dataclass, field, asdict
from .exceptions import ValidationError
@dataclass(frozen=True)
class Location:
    id: str; lat: float; lon: float; name: str=""
    def __post_init__(self):
        if not self.id: raise ValidationError("location id required")
        if not -90 <= self.lat <= 90: raise ValidationError(f"lat out of range: {self.lat}")
        if not -180 <= self.lon <= 180: raise ValidationError(f"lon out of range: {self.lon}")
@dataclass
class Vehicle:
    id: str; capacity: float=100.0; speed_kmh: float=40.0
    cost_per_km: float=1.0; fixed_cost: float=50.0
    max_route_km: float|None=None; max_stops: int|None=None
    start_minute: int=480
    def __post_init__(self):
        if self.capacity<=0: raise ValidationError("capacity must be > 0")
        if self.speed_kmh<=0: raise ValidationError("speed must be > 0")
        if self.cost_per_km<0 or self.fixed_cost<0: raise ValidationError("costs must be >= 0")
@dataclass
class Order:
    id: str; location: Location; demand: float=1.0; service_minutes: float=10.0
    window_start: int|None=None; window_end: int|None=None; priority: int=0
    def __post_init__(self):
        if not self.id: raise ValidationError("order id required")
        if self.demand<0: raise ValidationError("demand must be >= 0")
        if self.window_start is not None and self.window_end is not None and self.window_end<self.window_start:
            raise ValidationError("window_end before window_start")
@dataclass
class Stop:
    order_id: str; location_id: str; eta_minute: float|None=None; late_minutes: float=0.0
@dataclass
class Route:
    vehicle_id: str; order_ids: list=field(default_factory=list)
    distance_km: float=0.0; load: float=0.0; duration_minutes: float=0.0; cost: float=0.0
    stops: list=field(default_factory=list)
    @property
    def stop_count(self): return len(self.order_ids)
@dataclass
class Plan:
    routes: list=field(default_factory=list); unassigned: list=field(default_factory=list)
    @property
    def total_distance_km(self): return round(sum(r.distance_km for r in self.routes),4)
    @property
    def total_cost(self): return round(sum(r.cost for r in self.routes),4)
    @property
    def served(self): return sum(r.stop_count for r in self.routes)
    def to_dict(self): return asdict(self)
