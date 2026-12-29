from enum import StrEnum


IDADE_LIMITE_APROVACAO = 60
CAPITAL_LIMITE_APROVACAO_CENTAVOS = 50_000_000


class Status(StrEnum):
    PENDENCIA = "PENDENCIA"
    ANALISE_MANUAL = "ANALISE_MANUAL"
    APROVADA = "APROVADA"


def classificar(idade: int, capital_centavos: int, cadastro_completo: bool) -> Status:
    """Regra didática e fictícia; não corresponde a uma seguradora real."""
    if not cadastro_completo:
        return Status.PENDENCIA
    if (
        idade > IDADE_LIMITE_APROVACAO
        or capital_centavos > CAPITAL_LIMITE_APROVACAO_CENTAVOS
    ):
        return Status.ANALISE_MANUAL
    return Status.APROVADA
