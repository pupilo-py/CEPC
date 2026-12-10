from participante import Participante


class RepositorioParticipantes:
    def __init__(self) -> None:
        self._participantes: dict[int, Participante] = {}

    def _id_existe(self, id: int) -> bool:
        return id in self._participantes

    def cadastrar_participante(self, participante: Participante) -> None:
        if not self._id_existe(participante.id):
            self._participantes[participante.id] = participante

    def listar_participantes(self) -> str:
        retorno = ""
        
        for participante in self._participantes.values():
            retorno += repr(participante)

        return retorno

    def buscar_participante(self, id: int) -> Participante | None:
        return self._participantes.get(id)
