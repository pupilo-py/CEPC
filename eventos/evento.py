from abc import ABC, abstractmethod
from datetime import date


class Evento(ABC):
    _contador_id = 0

    def __init__(
        self,
        titulo: str,
        data_realizacao: date,
        duracao: int = 0,
        capacidade_maxima: int = 0,
    ) -> None:
        
        self._id = Evento._contador_id
        self._titulo = titulo
        self._data_realizacao = data_realizacao
        self._duracao = duracao
        self._capacidade_maxima = capacidade_maxima
        self._numero_inscricoes = 0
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
    def numero_inscricoes(self) -> int:
        return self._numero_inscricoes

    def vagas_disponiveis(self) -> int:
        return self._capacidade_maxima - self._numero_inscricoes

    def possui_vagas(self) -> bool:
        return self.vagas_disponiveis() > 0

    def incrementar_inscricoes(self) -> None:
        if self._numero_inscricoes < self._capacidade_maxima:
            self._numero_inscricoes += 1

    def decrementar_inscricoes(self) -> None:
        if self._numero_inscricoes > 0:
            self._numero_inscricoes -= 1
    
    @abstractmethod
    def estimar_custo(self) -> float:
        pass
