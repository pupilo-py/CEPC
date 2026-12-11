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
        ativa: bool = True,
    ) -> None:
        
        self._id: int = Inscricao._contador_id
        self._participante = participante
        self._evento = evento
        self._data_inscricao = data_inscricao
        self._ativa = ativa
        Inscricao._contador_id += 1
        self._evento.cadastrar_inscricao(self)

    def __repr__(self) -> str:
        status = "Ativa" if self._ativa else "Cancelada"
        retorno  = f"\n\nInscrição #{self._id} [{status}]\n"
        retorno += f"- {self._evento.__class__.__name__}: [{self._evento.id}] {self._evento.titulo}\n"
        retorno += f"- Participante: [{self._participante.id}] {self._participante.nome}\n"
        retorno += f"- Data: {self._data_inscricao}"
        return retorno

    @property
    def id(self) -> int:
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

    def cancelar(self) -> None:
        self._ativa = False
        self._evento.decrementar_inscricoes()
