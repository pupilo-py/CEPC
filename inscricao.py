from __future__ import annotations
from typing import TYPE_CHECKING

from eventos.evento import Evento

if TYPE_CHECKING:
    from participante import Participante


class Inscricao:
    _contador_id = 0

    def __init__(
        self,
        participante: Participante,
        evento: Evento,
        data_inscricao: str,
        ativa: bool = True,
    ) -> None:
        
        self._id = Inscricao._contador_id
        self._participante = participante
        self._evento = evento
        self._data_inscricao = data_inscricao
        self._ativa = ativa
        Inscricao._contador_id += 1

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
    def data_inscricao(self) -> str:
        return self._data_inscricao

    @property
    def ativa(self) -> bool:
        return self._ativa

    def cancelar(self) -> None:
        self._ativa = False
