# Evidências de execução — Seguro Vida API Tests

## Status report | Primeira execução (22/12/2026, horário de Brasília)

> **CI aprovada — 36 de 36 cenários passaram.**

| Métrica | Resultado |
| --- | ---: |
| Cenários executados | 36 |
| Aprovados | 36 |
| Reprovados | 0 |
| Ignorados | 0 |
| Taxa de aprovação | 100% |
| Tempo de execução do Pytest | 2,01 s |
| Ruff (lint e formatação) | Aprovado |

### Rastreabilidade

- Workflow: [API QA #1](https://github.com/Demetrios10/seguro-vida-api-tests/actions/runs/51225282507), disparado no evento push em main.
- Commit testado: [3e5e59f](https://github.com/Demetrios10/seguro-vida-api-tests/commit/3e5e59f7fdab36c8fb0d4e968d7dde1558021909).
- Ambiente: Ubuntu no GitHub Actions, Python 3.12, API FastAPI simulada em loopback e Playwright APIRequestContext.
- Resultado registrado em 23/12/2026 às 02:10 UTC (22/12 às 23:10 em Brasília).
- Artefato original: [evidencias-api (ZIP)](https://github.com/Demetrios10/seguro-vida-api-tests/actions/runs/51225282507#artifacts). Contém report.html e junit.xml. Disponibilidade prevista até 23/03/2027, conforme o GitHub.

### Cobertura por cenário

| Grupo | Cenários | Resultado |
| --- | ---: | --- |
| Disponibilidade e contrato OpenAPI | 2 | 2 aprovados |
| Tabela de decisão e limites | 10 | 10 aprovados |
| Validação de payload e identificador | 13 | 13 aprovados |
| Atualização e transições de estado | 6 | 6 aprovados |
| Exclusão e bloqueio de proposta aprovada | 3 | 3 aprovados |
| Proposta inexistente e independência dos recursos | 2 | 2 aprovados |
| **Total** | **36** | **36 aprovados** |

Classificação derivada da [suíte de testes deste commit](https://github.com/Demetrios10/seguro-vida-api-tests/blob/3e5e59f7fdab36c8fb0d4e968d7dde1558021909/tests/test_propostas.py), não cobertura percentual de linhas de código.

### Trecho da saída real do Pytest na CI

```text
collected 36 items

tests/test_propostas.py ....................................             [100%]

============================== 36 passed in 2.01s ==============================
```

## Como consultar as próximas evidências

1. Abra [Actions](https://github.com/Demetrios10/seguro-vida-api-tests/actions).
2. Escolha a execução correspondente ao commit que quer analisar.
3. Verifique o resultado do job **api** e, em Artifacts, baixe **evidencias-api**.
4. Extraia o ZIP. Abra report.html no navegador ou importe junit.xml na ferramenta de relatórios.

Para reproduzir localmente, com as dependências do [README do projeto](../README.md) instaladas:

```bash
python -m pytest -v --junitxml=reports/junit.xml --html=reports/report.html --self-contained-html
```

As métricas acima são um **registro histórico** da primeira pipeline. As novas execuções geram seus próprios relatórios automaticamente; os artefatos não sobrescrevem este registro. Todos os testes utilizam dados sintéticos e regras fictícias de seguros. Esta evidência não representa uma validação de sistemas de produção.
