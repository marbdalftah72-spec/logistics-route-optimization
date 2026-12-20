from .exceptions import ValidationError, NotFoundError
def validate_problem(depot, vehicles, orders):
    if depot is None: raise ValidationError("depot required")
    if not vehicles: raise ValidationError("at least one vehicle required")
    ids=[o.id for o in orders]
    if len(ids)!=len(set(ids)): raise ValidationError("duplicate order ids")
    vids=[v.id for v in vehicles]
    if len(vids)!=len(set(vids)): raise ValidationError("duplicate vehicle ids")
    for o in orders:
        if all(o.demand>v.capacity for v in vehicles):
            raise ValidationError(f"order {o.id} demand exceeds every vehicle capacity")
    return True
def require(condition, msg):
    if not condition: raise ValidationError(msg)
    return True
def get_order(orders, oid):
    for o in orders:
        if o.id==oid: return o
    raise NotFoundError(oid)
