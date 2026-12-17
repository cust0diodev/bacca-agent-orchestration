"""Coordenação líder/especialistas com aprovação vinculada ao hash do plano."""
from __future__ import annotations
import hashlib, json
from dataclasses import dataclass, field

EFFORT = {"mecanica": "leve", "comum": "medio", "arquitetura": "alto", "seguranca": "alto"}

@dataclass
class Task:
    id: str; title: str; owner: str; kind: str = "comum"
    depends_on: tuple = (); status: str = "pendente"
    @property
    def effort(self): return EFFORT[self.kind]

@dataclass
class Plan:
    version: int; tasks: list; approved_hash: str | None = None
    def digest(self):
        payload = json.dumps([(t.id, t.title, t.owner, t.kind, t.depends_on) for t in self.tasks], ensure_ascii=False)
        return hashlib.sha256(payload.encode()).hexdigest()
    def approve(self, digest):
        if digest != self.digest(): raise ValueError("hash nao confere com a versao")
        self.approved_hash = digest
    def revise(self, tasks):
        return Plan(self.version + 1, tasks)  # nova versao invalida aprovacao

class Orchestrator:
    def __init__(self, specialists): self.specialists = set(specialists); self.done = set()
    def run(self, plan, task_id):
        if plan.approved_hash != plan.digest(): raise PermissionError("plano sem aprovacao valida")
        task = next(t for t in plan.tasks if t.id == task_id)
        if task.owner not in self.specialists: raise ValueError("especialista desconhecido")
        if task_id in self.done: raise RuntimeError("execucao duplicada recusada")
        missing = [d for d in task.depends_on if d not in self.done]
        if missing: raise RuntimeError(f"dependencias pendentes: {missing}")
        task.status = "concluida"; self.done.add(task_id)
        return {"task": task_id, "owner": task.owner, "effort": task.effort, "status": task.status}
