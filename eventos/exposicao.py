from datetime import date
from eventos.evento import Evento


class Exposicao(Evento):
    _custo_sala: float = 500.0
    _custo_obra: float = 100.0

    def __init__(
        self,
        titulo: str,
        data_realizacao: date,
        quantidade_salas: int,
        quantidade_obras: int,
        duracao: int = 0,
        capacidade_maxima: int = 0,
    ) -> None:
        
        super().__init__(titulo, data_realizacao, duracao, capacidade_maxima)
        
        if quantidade_salas < 0:
            raise ValueError("A quantidade de salas não pode ser negativa.")

        if quantidade_obras < 0:
            raise ValueError("A quantidade de obras não pode ser negativa.")
        
        self._quantidade_salas = quantidade_salas
        self._quantidade_obras = quantidade_obras

    def __repr__(self) -> str:
        retorno = super().__repr__()
        retorno += f"Salas para Exposição: {self._quantidade_salas}\n"
        retorno += f"Obras em Exposição: {self._quantidade_obras}"
        return retorno

    @property
    def quantidade_salas(self) -> int:
        return self._quantidade_salas

    @property
    def quantidade_obras(self) -> int:
        return self._quantidade_obras

    def _estimar_custo(self) -> float:
        return self._quantidade_salas * self._custo_sala + self._quantidade_obras * self._custo_obra
