from __future__ import annotations

from eventos.evento import Evento
from eventos.musical import Musical
from inscricao import Inscricao


class Participante:

    def __init__(
        self,
        id: int,
        nome: str,
        email: str,
        telefone: str
    ) -> None:

        self._id = id
        self._nome = nome
        self._email = email
        self._telefone = telefone
        self._inscricoes: list[Inscricao] = []
        self._links_transmissoes: dict[str, str] = {}

    def __repr__(self) -> str:
        retorno  = f"\n[{self._id}]: {self._nome}\n\n"
        retorno += f"- Contatos:\n"
        retorno += f"   > Email: {self._email}\n"
        retorno += f"   > Telefone: {self._telefone}"
        return retorno

    @property
    def id(self) -> int:
        return self._id

    @property
    def nome(self) -> str:
        return self._nome

    @property
    def email(self) -> str:
        return self._email

    @property
    def telefone(self) -> str:
        return self._telefone

    @property
    def inscricoes(self) -> list[Inscricao]:
        return self._inscricoes

    @property
    def links_transmissoes(self) -> dict[str, str]:
        return self._links_transmissoes

    def realizar_inscricao(self, evento: Evento) -> None:
        pass

    def cancelar_inscricao(self, evento: Evento) -> None:
        pass
