"""Testa a regra fictícia de classificação sem servidor ou browser."""

import pytest

from app.regras import Status, classificar


@pytest.mark.parametrize(
    ("idade", "capital_centavos", "cadastro_completo", "esperado"),
    [
        (59, 49_999_999, True, Status.APROVADA),
        (60, 50_000_000, True, Status.APROVADA),
        (61, 50_000_000, True, Status.ANALISE_MANUAL),
        (60, 50_000_001, True, Status.ANALISE_MANUAL),
        (61, 50_000_001, False, Status.PENDENCIA),
    ],
)
def test_classificacao(idade, capital_centavos, cadastro_completo, esperado):
    assert classificar(idade, capital_centavos, cadastro_completo) is esperado
