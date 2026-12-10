from eventos.evento import Evento
from eventos.exposicao import Exposicao
from eventos.musical import Musical
from eventos.oficina import Oficina


class CatalogoEventos:
    def __init__(self) -> None:
        self._eventos: dict[str, dict[int, Evento]] = {}

    def _id_existe(self, id: int) -> bool:
        return any(id in subdicionario for subdicionario in self._eventos.values())

    def cadastrar_evento(self, evento: Evento) -> None:
        if not self._id_existe(evento.id):
            categoria = evento.__class__.__name__
            subdicionario = self._eventos.setdefault(categoria, {})
            subdicionario[evento.id] = evento

    def listar_eventos(self) -> str:
        retorno = "\n"
        
        for categoria in self._eventos.keys():
            retorno += f"{categoria}\n\n"
            for valor in self._eventos[categoria].values():
                retorno += f"{valor}\n\n"

        return retorno

    def buscar_evento(self, id: int) -> Evento | None:
        for subdicionario in self._eventos.values():
            if id in subdicionario:
                return subdicionario[id]
