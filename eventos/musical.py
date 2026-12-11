from datetime import date
from eventos.evento import Evento


class Musical(Evento):
    _custo_artista: float = 800.0

    def __init__(
        self,
        titulo: str,
        data_realizacao: date,
        estilo_musical: str,
        quantidade_artistas: int,
        link_transmissao: str = "",
        duracao: int = 0,
        capacidade_maxima: int = 0,
    ) -> None:
        
        super().__init__(titulo, data_realizacao, duracao, capacidade_maxima)
        self._estilo_musical = estilo_musical
        self._quantidade_artistas = quantidade_artistas
        self._link_transmissao = link_transmissao
        self._custo_estimado: float = self.estimar_custo()

    def __repr__(self) -> str:
        retorno = super().__repr__()
        retorno += f"Link: {self._link_transmissao}\n" if self._link_transmissao else ""
        retorno += f"Gênero Musical: {self._estilo_musical}\n"
        retorno += f"Artistas: {self._quantidade_artistas}"
        return retorno

    @property
    def estilo_musical(self) -> str:
        return self._estilo_musical

    @property
    def quantidade_artistas(self) -> int:
        return self._quantidade_artistas

    @property
    def link_transmissao(self) -> str:
        return self._link_transmissao

    @property
    def custo_estimado(self) -> float:
        return self._custo_estimado

    def estimar_custo(self) -> float:
        return self._quantidade_artistas * self._custo_artista
