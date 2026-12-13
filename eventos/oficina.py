from datetime import date
from eventos.evento import Evento


class Oficina(Evento):
    _custo_hora_atividade_pratica: float = 120.0

    def __init__(
        self,
        titulo: str,
        data_realizacao: date,
        tema: str,
        nome_instrutor: str,
        horas_atividades_praticas: int,
        duracao: int = 0,
        capacidade_maxima: int = 0,
    ) -> None:
        
        super().__init__(titulo, data_realizacao, duracao, capacidade_maxima)

        tema = tema.strip()
        nome_instrutor = nome_instrutor.strip()

        if not tema:
            raise ValueError("O tema da oficina não pode ser vazio.")

        if not nome_instrutor:
            raise ValueError("O nome do instrutor não pode ser vazio.")

        if horas_atividades_praticas < 0:
            raise ValueError("As horas de atividades práticas não podem ser negativas.")
        
        self._tema = tema
        self._nome_instrutor = nome_instrutor
        self._horas_atividades_praticas = horas_atividades_praticas

    def __repr__(self) -> str:
        retorno = super().__repr__()
        retorno += f"Tema: {self._tema}\n"
        retorno += f"Instrutor: {self._nome_instrutor}\n"
        retorno += f"Horas de Atividades Práticas: {self._horas_atividades_praticas}h"
        return retorno

    @property
    def tema(self) -> str:
        return self._tema

    @property
    def nome_instrutor(self) -> str:
        return self._nome_instrutor

    @property
    def horas_atividades_praticas(self) -> int:
        return self._horas_atividades_praticas

    def _estimar_custo(self) -> float:
        return self._horas_atividades_praticas * self._custo_hora_atividade_pratica
