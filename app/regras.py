from enum import StrEnum


class Status(StrEnum):
    PENDENCIA = "PENDENCIA"
    ANALISE_MANUAL = "ANALISE_MANUAL"
    APROVADA = "APROVADA"


def classificar(idade: int, capital_centavos: int, cadastro_completo: bool) -> Status:
    """Regra didática e fictícia; não corresponde a uma seguradora real."""
    if not cadastro_completo:
        return Status.PENDENCIA
    if idade > 60 or capital_centavos > 50_000_000:
        return Status.ANALISE_MANUAL
    return Status.APROVADA
