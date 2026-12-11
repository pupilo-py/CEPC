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

        if id < 0:
            raise ValueError("O ID do participante deve ser um número positivo.")

        nome = nome.strip()
        email = email.strip()
        telefone = telefone.strip()

        if not nome:
            raise ValueError("O nome do participante não pode ser vazio.")

        if not email or "@" not in email:
            raise ValueError("O e-mail do participante deve ser válido.")

        usuario, _, dominio = email.partition("@")
        if not usuario or not dominio or "." not in dominio:
            raise ValueError("O e-mail do participante deve ser válido.")

        digitos_telefone = "".join(ch for ch in telefone if ch.isdigit())
        if not telefone or len(digitos_telefone) < 8:
            raise ValueError("O telefone do participante deve ser válido.")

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
        if not evento.possui_vagas():
            raise ValueError("O evento não possui vagas disponíveis.")

        if self.esta_inscrito(evento):
            raise ValueError("O participante já possui inscrição ativa neste evento.")
        
        inscricao = Inscricao(self, evento, date.today())        

        if inscricao.id is None or inscricao.id not in evento.inscricoes:
            raise ValueError("Não foi possível concluir ou confirmar a inscrição no evento.")
        
        self._inscricoes[evento.id] = inscricao
    
    def cancelar_inscricao(self, evento: Evento) -> None:
        inscricao = self._inscricoes.get(evento.id)
        if inscricao is not None and inscricao.ativa:
            inscricao.cancelar()

    def esta_inscrito(self, evento: Evento) -> bool:
        inscricao = self._inscricoes.get(evento.id)
        return inscricao is not None and inscricao.ativa
