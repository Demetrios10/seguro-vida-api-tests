# Plano de testes — propostas de seguro de vida (laboratório fictício)

## Regras de classificação

- R01: idade inteira de 18 a 80 anos; capital inteiro de R$ 1.000,00 a R$ 5.000.000,00; cadastro completo booleano. Campos ausentes, extras e tipos inválidos retornam 422.
- R02: cadastro pendente sempre leva a PENDENCIA, independentemente de idade e capital.
- R03: com cadastro completo, idade > 60 ou capital > R$ 500.000,00 leva a ANALISE_MANUAL.
- R04: com cadastro completo e nenhum critério acima dos limites, leva a APROVADA.
- R05: a atualização do cadastro só é permitida em PENDENCIA e recalcula o status; demais retornam 409.
- R06: DELETE permitida em PENDENCIA e ANALISE_MANUAL, vedada em APROVADA; nova consulta após exclusão retorna 404.

## Tabela de decisão

| Cadastro completo | Idade > 60 | Capital > R$ 500 mil | Status |
| --- | --- | --- | --- |
| Não | Qualquer | Qualquer | PENDENCIA |
| Sim | Não | Não | APROVADA |
| Sim | Sim | Não | ANALISE_MANUAL |
| Sim | Não | Sim | ANALISE_MANUAL |
| Sim | Sim | Sim | ANALISE_MANUAL |

## Estratégia

| Requisito | Técnica e evidência |
| --- | --- |
| R01 | Particionamento de equivalência, valores-limite, tipos, campos obrigatórios |
| R02–R04 | Tabela de decisão, limite de 60/61 anos e R$ 500.000,00/500.000,01 |
| R05 | Transição de estados, preservação do estado em erro |
| R06 | Exclusão, conflitos, consulta posterior e independência dos recursos |
| Contrato REST | Status HTTP, corpo JSON, Location, UUID, OpenAPI, corpo vazio no 204 |

Os cenários validam respostas de uma API real iniciada localmente para cada sessão de testes. Nenhuma regra importa funções da implementação para calcular o resultado esperado; os valores esperados são explícitos nos testes.
