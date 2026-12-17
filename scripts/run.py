import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parents[1]))
from orchestrator import Plan, Task, Orchestrator
plan = Plan(1, [Task("t1","Triar pedidos da manhã","lira","mecanica"),
                Task("t2","Documentar resultado","bento","comum",("t1",))])
plan.approve(plan.digest())
orc = Orchestrator(["lira","bento"])
print(orc.run(plan,"t1")); print(orc.run(plan,"t2"))
