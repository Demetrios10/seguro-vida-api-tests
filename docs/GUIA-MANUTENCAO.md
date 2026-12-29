# Guia de manutenção e qualidade

## Responsabilidades e arquitetura

`app/regras.py` contém a classificação fictícia; `app/modelos.py` valida o contrato; `app/main.py` concentra os endpoints; `tests/` separa regressão unitária de casos REST com servidor local.

## Verificação antes de enviar alterações

Execute na raiz do projeto, em um ambiente isolado. Consulte o README para a instalação e a suíte completa.

```bash
python -m pip install -r requirements.txt
python -m ruff check .
python -m ruff format --check .
python -m pytest -q tests/test_regras.py
```

A execução rápida não substitui os testes de integração/E2E definidos nos workflows. Confira o resultado e os artefatos da revisão no GitHub Actions.

## Riscos específicos

As regras são exclusivamente didáticas e não representam seguradora real. Cubra igualdade e vizinhança dos limites, priorização de pendência e transições inválidas; valores em centavos devem permanecer inteiros.

## Checklist de revisão

- [ ] Nomes claros e funções com uma responsabilidade; preservar contratos públicos e a arquitetura existente.
- [ ] Cobrir o comportamento alterado com testes determinísticos, incluindo caso negativo ou de fronteira quando aplicável.
- [ ] Evitar código duplicado, dependências desnecessárias e dados sensíveis em código, logs ou relatórios.
- [ ] Atualizar configuração/documentação quando a execução mudar; preservar evidências históricas.
- [ ] Revisar o diff e verificar todos os checks aplicáveis antes do merge. Não tratar validação parcial como aprovação da suíte completa.
