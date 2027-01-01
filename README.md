# BACCA Agent Orchestration

Coordenador de agentes que uso para não deixar cada modelo trabalhando por conta própria. Um agente líder quebra o objetivo em tarefas, chama só o especialista necessário e consolida o resultado. O resto fica parado — agente ocioso não precisa fingir atividade.

## Por que fiz assim

O problema não era falta de modelo, era falta de ordem: tarefa duplicada, execução sem aprovação e modelo caro resolvendo coisa mecânica. Então as regras ficaram explícitas no código:

- cada tarefa tem responsável, dependência e critério de aceite;
- modelo e esforço acompanham a dificuldade da tarefa, não o contrário;
- aprovação vale para uma versão exata do plano, identificada por hash. Mudou o plano, aprova de novo;
- tarefa com dependência aberta não roda, e rodar a mesma tarefa duas vezes é recusado.

A parte do hash parece burocracia até o dia em que alguém aprova uma versão e o sistema executa outra. Aí vira a parte mais importante do projeto.

## Rodando

```bash
python3 -m unittest discover -s tests -v
python3 scripts/run.py
```

Sem dependências. O núcleo é Python puro e os testes cobrem aprovação, dependência e duplicação.

## Estado atual

O motor de coordenação está aqui. Conectores de execução e persistência ficam fora deste repositório, então ele roda em memória — bom para testar as regras, não é onde a operação mora.

## Como se conecta ao ecossistema BACCA

O [Escritório Virtual](https://github.com/cust0diodev/virtual-office) é a camada visual de acompanhamento do trabalho. A sede privada ganhou uma organização por andares e áreas; isso não altera as regras de aprovação de planos nem transforma uma indicação visual em execução real. O motor público deste repositório continua independente dos conectores operacionais.

[Portfólio de soluções BACCA](https://portfolio.baccacompany.tech/)
