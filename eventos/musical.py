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

        if not estilo_musical.strip():
            raise ValueError("O estilo musical não pode ser vazio.")

        if quantidade_artistas < 0:
            raise ValueError("A quantidade de artistas não pode ser negativa.")

        link = link_transmissao.strip()
        formatado = link.startswith(("http://", "https://")) and " " not in link
        
        if link and not formatado:
            raise ValueError("O link de transmissão deve ser uma URL válida.")

        self._estilo_musical = estilo_musical.strip()
        self._quantidade_artistas = quantidade_artistas
        self._link_transmissao = link

    def __repr__(self) -> str:
        retorno = super().__repr__()
        retorno += f"Transmissão ao Vivo: Sim\n" if self._link_transmissao else ""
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
    def tem_link(self):
        return bool(self._link_transmissao)

    def _formatar_detalhes(self) -> str:
        return self.__repr__().replace("Transmissão ao Vivo: Sim", f"Transmissão ao Vivo: {self._link_transmissao}", 1)

    def _estimar_custo(self) -> float:
        return self._quantidade_artistas * self._custo_artista
