from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.regras import Status


class PropostaEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    idade: int = Field(ge=18, le=80)
    capital_centavos: int = Field(ge=100_000, le=500_000_000)
    cadastro_completo: bool


class AtualizacaoCadastro(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    cadastro_completo: bool


class Proposta(PropostaEntrada):
    id: UUID
    status: Status
