from __future__ import annotations
from typing import TYPE_CHECKING
from datetime import date

from eventos.evento import Evento

if TYPE_CHECKING:
    from participante import Participante


class Inscricao:
    _contador_id: int = 0

    def __init__(
        self,
        participante: Participante,
        evento: Evento,
        data_inscricao: date,
    ) -> None:

        from participante import Participante

        if not isinstance(participante, Participante):
            raise ValueError("Participante inválido para a inscrição.")

        if not isinstance(evento, Evento):
            raise ValueError("Evento inválido para a inscrição.")

        if not isinstance(data_inscricao, date):
            raise ValueError("A data de inscrição deve ser uma data válida.")

        if data_inscricao > evento.data_realizacao:
            raise ValueError("A data de inscrição não pode ser posterior à data de realização do evento.")
        
        self._id: int | None = None
        self._participante = participante
        self._evento = evento
        self._data_inscricao = data_inscricao
        self._ativa: bool = True
        self._evento.cadastrar_inscricao(self)

    def __repr__(self) -> str:
        status = "Ativa" if self._ativa else "Cancelada"
        retorno  = f"\n\nInscrição #{self._id} [{status}]\n"
        retorno += f"- {self._evento.__class__.__name__}: [{self._evento.id}] {self._evento.titulo}\n"
        retorno += f"- Participante: [{self._participante.id}] {self._participante.nome}\n"
        retorno += f"- Data: {self._data_inscricao}"
        return retorno

    @property
    def id(self) -> int | None:
        return self._id

    @property
    def participante(self) -> Participante:
        return self._participante

    @property
    def evento(self) -> Evento:
        return self._evento

    @property
    def data_inscricao(self) -> date:
        return self._data_inscricao

    @property
    def ativa(self) -> bool:
        return self._ativa

    def definir_id(self) -> int:
        if self._id is None:
            self._id = Inscricao._contador_id
            Inscricao._contador_id += 1
        return self._id

    def cancelar(self) -> None:
        if self._ativa:
            self._ativa = False
            self._evento.decrementar_inscricoes()
