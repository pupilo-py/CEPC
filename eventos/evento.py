from __future__ import annotations
from typing import TYPE_CHECKING
from abc import ABC, abstractmethod
from datetime import date

if TYPE_CHECKING:
    from inscricao import Inscricao


class Evento(ABC):
    _contador_id: int = 0

    def __init__(
        self,
        titulo: str,
        data_realizacao: date,
        duracao: int = 0,
        capacidade_maxima: int = 0,
    ) -> None:

        if not titulo.strip():
            raise ValueError("O título do evento não pode ser vazio.")

        if not isinstance(data_realizacao, date):
            raise ValueError("A data de realização deve ser uma data válida.")

        if duracao < 0:
            raise ValueError("A duração não pode ser negativa.")

        if capacidade_maxima < 0:
            raise ValueError("A capacidade máxima não pode ser negativa.")
        
        self._id: int = Evento._contador_id
        self._titulo = titulo.strip()
        self._data_realizacao = data_realizacao
        self._duracao = duracao
        self._capacidade_maxima = capacidade_maxima
        self._inscricoes: dict[int, Inscricao] = {}
        self._numero_inscricoes: int = 0
        Evento._contador_id += 1

    def __repr__(self) -> str:
        retorno  = f"[{self._id}]: {self._titulo}\n"
        retorno += f"Dia: {self._data_realizacao}\n"
        retorno += f"Duração: {self._duracao}h\n"
        retorno += f"Lotação: {self._capacidade_maxima} participantes\n"
        retorno += f"Inscrições: {self._numero_inscricoes}\n"
        retorno += f"Vagas Disponíveis: {self.vagas_disponiveis()}\n"
        return retorno
    
    @property
    def id(self) -> int:
        return self._id

    @property
    def titulo(self) -> str:
        return self._titulo

    @property
    def data_realizacao(self) -> date:
        return self._data_realizacao

    @property
    def duracao(self) -> int:
        return self._duracao

    @property
    def capacidade_maxima(self) -> int:
        return self._capacidade_maxima

    @property
    def inscricoes(self) -> dict[int, Inscricao]:
        return self._inscricoes

    @property
    def numero_inscricoes(self) -> int:
        return self._numero_inscricoes

    @property
    def custo_estimado(self) -> float:
        return self._estimar_custo()

    def vagas_disponiveis(self) -> int:
        return self._capacidade_maxima - self._numero_inscricoes

    def possui_vagas(self) -> bool:
        return self.vagas_disponiveis() > 0

    def cadastrar_inscricao(self, inscricao: Inscricao) -> None:
        if inscricao.ativa and self.possui_vagas():
            if (inscricao_id := inscricao.definir_id()) not in self._inscricoes:
                self._inscricoes[inscricao_id] = inscricao
                self._incrementar_inscricoes()

    def cancelar_inscricao(self, inscricao_id: int) -> None:
        inscricao = self._inscricoes.get(inscricao_id) 
        
        if inscricao is not None and inscricao.ativa:
            inscricao.cancelar()

    def listar_inscricoes(self) -> str:
        retorno = ""
        for inscricao in self._inscricoes.values():
            if inscricao.ativa:
                retorno += repr(inscricao)
        return retorno

    def _incrementar_inscricoes(self) -> None:
        if self._numero_inscricoes < self._capacidade_maxima:
            self._numero_inscricoes += 1

    def decrementar_inscricoes(self) -> None:
        if self._numero_inscricoes > 0:
            self._numero_inscricoes -= 1
    
    @abstractmethod
    def _estimar_custo(self) -> float:
        pass
