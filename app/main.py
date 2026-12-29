from threading import Lock
from uuid import UUID, uuid4

from fastapi import FastAPI, HTTPException, Response, status

from app.modelos import AtualizacaoCadastro, Proposta, PropostaEntrada
from app.regras import Status, classificar


def criar_app() -> FastAPI:
    app = FastAPI(title="Laboratório API Seguro de Vida", version="1.0.0")
    propostas: dict[UUID, Proposta] = {}
    lock = Lock()

    def localizar(proposta_id: UUID) -> Proposta:
        proposta = propostas.get(proposta_id)
        if proposta is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Proposta não encontrada"
            )
        return proposta

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.post("/propostas", status_code=status.HTTP_201_CREATED, response_model=Proposta)
    def criar_proposta(dados: PropostaEntrada, response: Response) -> Proposta:
        proposta = Proposta(
            id=uuid4(),
            **dados.model_dump(),
            status=classificar(dados.idade, dados.capital_centavos, dados.cadastro_completo),
        )
        with lock:
            propostas[proposta.id] = proposta
        response.headers["Location"] = f"/propostas/{proposta.id}"
        return proposta

    @app.get("/propostas/{proposta_id}", response_model=Proposta)
    def consultar_proposta(proposta_id: UUID) -> Proposta:
        with lock:
            return localizar(proposta_id)

    @app.patch("/propostas/{proposta_id}/cadastro", response_model=Proposta)
    def atualizar_cadastro(proposta_id: UUID, dados: AtualizacaoCadastro) -> Proposta:
        with lock:
            atual = localizar(proposta_id)
            if atual.status != Status.PENDENCIA:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT, detail="Cadastro não está pendente"
                )
            campos = {
                "cadastro_completo": dados.cadastro_completo,
                "status": classificar(atual.idade, atual.capital_centavos, dados.cadastro_completo),
            }
            proposta_atualizada = atual.model_copy(update=campos)
            propostas[proposta_id] = proposta_atualizada
            return proposta_atualizada

    @app.delete("/propostas/{proposta_id}", status_code=status.HTTP_204_NO_CONTENT)
    def excluir_proposta(proposta_id: UUID) -> Response:
        with lock:
            proposta = localizar(proposta_id)
            if proposta.status == Status.APROVADA:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="Proposta aprovada não pode ser excluída",
                )
            del propostas[proposta_id]
        return Response(status_code=status.HTTP_204_NO_CONTENT)

    return app


app = criar_app()
