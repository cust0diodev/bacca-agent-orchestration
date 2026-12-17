import sys, pathlib, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parents[1]))
from orchestrator import Plan, Task, Orchestrator

class TestOrchestrator(unittest.TestCase):
    def setUp(self):
        self.plan = Plan(1, [Task("t1","Triar pedidos","lira","mecanica"),
                             Task("t2","Revisar desempenho","nilo","arquitetura",("t1",))])
        self.orc = Orchestrator(["lira","nilo"])
    def test_sem_aprovacao_nao_roda(self):
        with self.assertRaises(PermissionError): self.orc.run(self.plan,"t1")
    def test_fluxo_com_dependencia(self):
        self.plan.approve(self.plan.digest())
        with self.assertRaises(RuntimeError): self.orc.run(self.plan,"t2")
        self.assertEqual(self.orc.run(self.plan,"t1")["effort"],"leve")
        self.assertEqual(self.orc.run(self.plan,"t2")["effort"],"alto")
    def test_duplicada_recusada(self):
        self.plan.approve(self.plan.digest()); self.orc.run(self.plan,"t1")
        with self.assertRaises(RuntimeError): self.orc.run(self.plan,"t1")
    def test_nova_versao_invalida_aprovacao(self):
        self.plan.approve(self.plan.digest())
        v2 = self.plan.revise(self.plan.tasks)
        with self.assertRaises(PermissionError): self.orc.run(v2,"t1")
if __name__ == "__main__": unittest.main()
