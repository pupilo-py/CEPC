from __future__ import annotations
from datetime import date

from eventos.evento import Evento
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
        self._inscricoes: dict[int, Inscricao] = {}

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
    def inscricoes(self) -> dict[int, Inscricao]:
        return self._inscricoes

    def listar_inscricoes(self) -> str:
        retorno = ""
        for inscricao in self._inscricoes.values():
            if inscricao.ativa:
                retorno += repr(inscricao)
        return retorno

    def realizar_inscricao(self, evento: Evento) -> None:
        if evento.possui_vagas() and not self.esta_inscrito(evento):
            inscricao = Inscricao(self, evento, date.today())        

            if inscricao.id is not None and inscricao.id in evento.inscricoes:
                self._inscricoes[evento.id] = inscricao
    
    def cancelar_inscricao(self, evento: Evento) -> None:
        inscricao = self._inscricoes.get(evento.id)
        if inscricao is not None and inscricao.ativa:
            inscricao.cancelar()

    def esta_inscrito(self, evento: Evento) -> bool:
        inscricao = self._inscricoes.get(evento.id)
        return inscricao is not None and inscricao.ativa
