import argparse, sys, json
from .api import LogisticsAPI, demo_problem
from .persistence import load_problem, save_plan
def build_parser():
    p=argparse.ArgumentParser(prog="logistics-opt",description="Logistics route optimization")
    sub=p.add_subparsers(dest="cmd",required=True)
    d=sub.add_parser("demo",help="run demo problem")
    d.add_argument("--orders",type=int,default=12); d.add_argument("--vehicles",type=int,default=3)
    d.add_argument("--seed",type=int,default=7); d.add_argument("--strategy",choices=["savings","cluster"],default="savings")
    d.add_argument("--format",choices=["text","json","csv"],default="text"); d.add_argument("--save-plan")
    s=sub.add_parser("solve",help="solve a JSON problem file")
    s.add_argument("path"); s.add_argument("--format",choices=["text","json","csv"],default="text")
    s.add_argument("--strategy",choices=["savings","cluster"],default="savings"); s.add_argument("--save-plan")
    w=sub.add_parser("what-if",help="traffic what-if on demo")
    w.add_argument("--orders",type=int,default=12); w.add_argument("--vehicles",type=int,default=3)
    return p
def main(argv=None):
    args=build_parser().parse_args(argv)
    if args.cmd=="demo":
        api=demo_problem(args.orders,args.vehicles,args.seed); plan=api.optimize(strategy=args.strategy)
        print(api.report(plan,fmt=args.format))
        if args.save_plan: save_plan(args.save_plan,plan)
    elif args.cmd=="solve":
        depot,vehicles,orders=load_problem(args.path)
        api=LogisticsAPI(); api.add_depot(depot)
        for v in vehicles: api.add_vehicle(v)
        for o in orders: api.add_order(o)
        plan=api.optimize(strategy=args.strategy); print(api.report(plan,fmt=args.format))
        if args.save_plan: save_plan(args.save_plan,plan)
    elif args.cmd=="what-if":
        api=demo_problem(args.orders,args.vehicles); print(json.dumps(api.what_if(),indent=2))
    return 0
if __name__=="__main__": sys.exit(main())
