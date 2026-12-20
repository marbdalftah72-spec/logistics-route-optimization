import sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]))
from logistics_route_opt import demo_problem
api=demo_problem(12,3)
print(api.report(api.optimize()))
print(api.kpis())
