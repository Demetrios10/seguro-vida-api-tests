from uuid import UUID, uuid4

import pytest


def dados(idade=40, capital_centavos=10_000_000, cadastro_completo=True):
    return {
        "idade": idade,
        "capital_centavos": capital_centavos,
        "cadastro_completo": cadastro_completo,
    }


def criar(api, payload):
    resposta = api.post("/propostas", data=payload)
    assert resposta.status == 201, resposta.text()
    assert resposta.headers["content-type"].startswith("application/json")
    proposta = resposta.json()
    assert UUID(proposta["id"]).version == 4
    assert resposta.headers["location"] == f"/propostas/{proposta['id']}"
    assert {chave: proposta[chave] for chave in payload} == payload
    return proposta


def test_health(api):
    resposta = api.get("/health")
    assert resposta.status == 200
    assert resposta.json() == {"status": "ok"}


@pytest.mark.parametrize(
    "idade,capital,completo,esperado",
    [
        (60, 50_000_000, True, "APROVADA"),
        (61, 50_000_000, True, "ANALISE_MANUAL"),
        (60, 50_000_001, True, "ANALISE_MANUAL"),
        (61, 50_000_001, True, "ANALISE_MANUAL"),
        (60, 50_000_000, False, "PENDENCIA"),
        (61, 50_000_000, False, "PENDENCIA"),
        (60, 50_000_001, False, "PENDENCIA"),
        (61, 50_000_001, False, "PENDENCIA"),
        (18, 100_000, True, "APROVADA"),
        (80, 500_000_000, True, "ANALISE_MANUAL"),
    ],
    ids=[
        "limites",
        "idade-acima",
        "capital-acima",
        "ambos-acima",
        "pendencia",
        "pendencia-idade-acima",
        "pendencia-capital-acima",
        "pendencia-tem-prioridade",
        "minimos",
        "maximos",
    ],
)
def test_tabela_decisao_e_limites(api, idade, capital, completo, esperado):
    proposta = criar(api, dados(idade, capital, completo))
    assert proposta["status"] == esperado
    consulta = api.get(f"/propostas/{proposta['id']}")
    assert consulta.status == 200
    assert consulta.json() == proposta


@pytest.mark.parametrize(
    "alteracao,campo",
    [
        ({"idade": 17}, "idade"),
        ({"idade": 81}, "idade"),
        ({"idade": "60"}, "idade"),
        ({"idade": True}, "idade"),
        ({"capital_centavos": 99_999}, "capital_centavos"),
        ({"capital_centavos": 500_000_001}, "capital_centavos"),
        ({"capital_centavos": 100_000.5}, "capital_centavos"),
        ({"cadastro_completo": "sim"}, "cadastro_completo"),
        ({"campo_extra": "x"}, "campo_extra"),
    ],
)
def test_payload_invalido(api, alteracao, campo):
    resposta = api.post("/propostas", data={**dados(), **alteracao})
    assert resposta.status == 422
    assert any(erro["loc"][-1] == campo for erro in resposta.json()["detail"])


@pytest.mark.parametrize("campo", ["idade", "capital_centavos", "cadastro_completo"])
def test_campo_obrigatorio(api, campo):
    payload = dados()
    del payload[campo]
    resposta = api.post("/propostas", data=payload)
    assert resposta.status == 422
    assert any(erro["loc"][-1] == campo for erro in resposta.json()["detail"])


@pytest.mark.parametrize(
    "idade,capital,esperado",
    [
        (60, 50_000_000, "APROVADA"),
        (61, 50_000_000, "ANALISE_MANUAL"),
        (60, 50_000_001, "ANALISE_MANUAL"),
    ],
)
def test_completar_cadastro_reclassifica(api, idade, capital, esperado):
    inicial = criar(api, dados(idade, capital, False))
    assert inicial["status"] == "PENDENCIA"
    caminho = f"/propostas/{inicial['id']}"
    resposta = api.patch(f"{caminho}/cadastro", data={"cadastro_completo": True})
    assert resposta.status == 200
    assert resposta.json() == {**inicial, "cadastro_completo": True, "status": esperado}
    assert api.get(caminho).json() == resposta.json()


@pytest.mark.parametrize("payload", [dados(), dados(61)])
def test_atualizacao_fora_de_pendencia_rejeitada(api, payload):
    proposta = criar(api, payload)
    caminho = f"/propostas/{proposta['id']}"
    resposta = api.patch(f"{caminho}/cadastro", data={"cadastro_completo": False})
    assert resposta.status == 409
    assert api.get(caminho).json() == proposta


@pytest.mark.parametrize("payload", [dados(cadastro_completo=False), dados(61)])
def test_excluir_proposta(api, payload):
    proposta = criar(api, payload)
    caminho = f"/propostas/{proposta['id']}"
    resposta = api.delete(caminho)
    assert resposta.status == 204
    assert resposta.body() == b""
    assert api.get(caminho).status == 404
    assert api.delete(caminho).status == 404


def test_exclusao_apos_aprovacao_bloqueada(api):
    proposta = criar(api, dados())
    caminho = f"/propostas/{proposta['id']}"
    assert api.delete(caminho).status == 409
    assert api.get(caminho).json() == proposta


def test_proposta_inexistente(api):
    caminho = f"/propostas/{uuid4()}"
    assert api.get(caminho).status == 404
    assert api.delete(caminho).status == 404
    assert api.patch(f"{caminho}/cadastro", data={"cadastro_completo": True}).status == 404


def test_identificador_malformado(api):
    assert api.get("/propostas/invalido").status == 422


def test_atualizacao_invalida_preserva_estado(api):
    proposta = criar(api, dados(cadastro_completo=False))
    caminho = f"/propostas/{proposta['id']}"
    assert api.patch(f"{caminho}/cadastro", data={"cadastro_completo": 1}).status == 422
    assert api.get(caminho).json() == proposta


def test_propostas_independentes(api):
    primeira = criar(api, dados(cadastro_completo=False))
    segunda = criar(api, dados(cadastro_completo=False))
    assert primeira["id"] != segunda["id"]
    assert api.delete(f"/propostas/{primeira['id']}").status == 204
    assert api.get(f"/propostas/{segunda['id']}").json() == segunda


def test_contrato_openapi(api):
    resposta = api.get("/openapi.json")
    assert resposta.status == 200
    paths = resposta.json()["paths"]
    assert "201" in paths["/propostas"]["post"]["responses"]
    assert "204" in paths["/propostas/{proposta_id}"]["delete"]["responses"]
    assert "patch" in paths["/propostas/{proposta_id}/cadastro"]
