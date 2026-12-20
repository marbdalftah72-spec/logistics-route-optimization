import json
from dataclasses import asdict
from .models import Location, Vehicle, Order, Route, Plan, Stop
def save_problem(path, depot, vehicles, orders):
    data={"depot":asdict(depot),"vehicles":[asdict(v) for v in vehicles],
          "orders":[{**asdict(o)} for o in orders]}
    with open(path,"w",encoding="utf-8") as f: json.dump(data,f,indent=2)
    return path
def load_problem(path):
    with open(path,encoding="utf-8") as f: d=json.load(f)
    depot=Location(**d["depot"]); vehicles=[Vehicle(**v) for v in d["vehicles"]]
    orders=[]
    for o in d["orders"]:
        o=dict(o); o["location"]=Location(**o["location"]); orders.append(Order(**o))
    return depot,vehicles,orders
def save_plan(path, plan):
    with open(path,"w",encoding="utf-8") as f: json.dump(plan.to_dict(),f,indent=2)
    return path
def load_plan(path):
    with open(path,encoding="utf-8") as f: d=json.load(f)
    routes=[]
    for r in d["routes"]:
        r=dict(r); r["stops"]=[Stop(**s) for s in r.get("stops",[])]; routes.append(Route(**r))
    return Plan(routes=routes, unassigned=d.get("unassigned",[]))
