from eventos.evento import Evento


class CatalogoEventos:
    def __init__(self) -> None:
        self._eventos: dict[str, dict[int, Evento]] = {}

    def _id_existe(self, id: int) -> bool:
        return any(id in subdicionario for subdicionario in self._eventos.values())

    def cadastrar_evento(self, evento: Evento) -> None:
        if self._id_existe(evento.id):
            raise ValueError(f"Já existe um evento cadastrado com o código {evento.id}.")
        
        categoria = evento.__class__.__name__
        subdicionario = self._eventos.setdefault(categoria, {})
        subdicionario[evento.id] = evento

    def listar_eventos(self) -> str:
        eventos_ordenados = [
            evento
            for subdicionario in self._eventos.values()
            for evento in subdicionario.values()
        ]
        
        eventos_ordenados.sort(key=lambda evento: (evento.data_realizacao, evento.id))

        if not eventos_ordenados:
            return "\nNenhum evento cadastrado."
        
        retorno = "\n"
        for evento in eventos_ordenados:
            retorno += f"[{evento.__class__.__name__}] {repr(evento)}\n"

        return retorno

    def buscar_evento(self, id: int) -> Evento | None:
        for subdicionario in self._eventos.values():
            if id in subdicionario:
                return subdicionario[id]
