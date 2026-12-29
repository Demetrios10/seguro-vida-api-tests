# Seguro de Vida API | Python + Playwright + Pytest

[![CI](https://github.com/Demetrios10/seguro-vida-api-tests/actions/workflows/ci.yml/badge.svg)](https://github.com/Demetrios10/seguro-vida-api-tests/actions/workflows/ci.yml)

Laboratório independente de **automação de testes de API REST**, com uma aplicação local FastAPI para praticar regras de negócio, análise de limites, tabelas de decisão e contratos HTTP. Não representa API, processos ou critérios de seguradora real. Todos os dados são sintéticos; não há integração externa, autenticação real nem persistência de dados. **Não utilize em produção.**

## Tecnologias

- Python 3.12, FastAPI e Uvicorn (API simulada)
- Playwright APIRequestContext (requisições HTTP reais, sem abrir navegador)
- Pytest (fixtures com ciclo de vida controlado, parametrização e assertions)
- Ruff (formatação e análise estática)
- GitHub Actions (workflow incluído) e evidências JUnit/HTML

## Executar localmente no VS Code

Na pasta raiz, com Python 3.12 instalado:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m pytest -v
```

Em Linux/macOS:

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pytest -v
```

Os testes iniciam automaticamente uma instância isolada em loopback e uma porta livre; desligam-na ao terminar. Não precisam de Chromium instalado, API de terceiros, dados reais, token ou servidor aberto manualmente.

### Gerar evidências e conferir estilo

Com o Python do ambiente selecionado:

```bash
python -m ruff check .
python -m ruff format --check .
python -m pytest --junitxml=reports/junit.xml --html=reports/report.html --self-contained-html
```

Abra `reports/report.html` para ver os cenários executados. O arquivo `reports/junit.xml` serve para integração com ferramentas de CI. O workflow incluído roda a mesma sequência e disponibiliza esses artefatos. O projeto está publicado no GitHub e a [execução de 23/12/2026](https://github.com/Demetrios10/seguro-vida-api-tests/actions/runs/51225942678) aprovou 36 cenários, lint e formatação. Consulte o [relatório de evidências](evidencias/README.md) para a execução inicial e a aba Actions para resultados recentes. Os artefatos são temporários.

### Testar a API manualmente

```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Abra http://127.0.0.1:8000/docs para testar via Swagger. Exemplo JSON de POST /propostas:

```json
{
  "idade": 61,
  "capital_centavos": 50000000,
  "cadastro_completo": false
}
```

O capital é armazenado como inteiro em centavos, evitando arredondamento monetário. O retorno esperado é `PENDENCIA` (a pendência tem prioridade sobre critérios de análise manual). Após completar o cadastro, o resultado esperado é `ANALISE_MANUAL`.

## Endpoints e critérios

| Método | Rota | Respostas esperadas |
| --- | --- | --- |
| GET | /health | 200 |
| POST | /propostas | 201, Location, 422 |
| GET | /propostas/{id} | 200, 404, 422 |
| PATCH | /propostas/{id}/cadastro | 200, 404, 409, 422 |
| DELETE | /propostas/{id} | 204 sem corpo, 404, 409, 422 |
| GET | /openapi.json | 200 |

As regras, incluindo exclusão e atualização de propostas, são **exclusivamente didáticas**. Consulte [tabela de decisão e estratégia de testes](docs/PLANO-DE-TESTES.md).

## Organização

```text
app/
  main.py           # rotas e armazenamento em memória
  modelos.py        # contratos e validações
  regras.py         # classificação de propostas
tests/
  conftest.py       # servidor e contexto HTTP
  test_propostas.py # cenários de API parametrizados
docs/
  PLANO-DE-TESTES.md
.github/workflows/
  ci.yml
```

A suíte é de regressão funcional da API simulada, não um teste de segurança, desempenho ou integração com ambientes reais. A cobertura relatada é por cenário executado, não percentual de cobertura de código.

[Guia de manutenção e qualidade](docs/GUIA-MANUTENCAO.md) — arquitetura, comandos de verificação e checklist de revisão.
