
import unittest
from datetime import date

from participante import Participante
from eventos.exposicao import Exposicao
from repositorios.catalogo_eventos import CatalogoEventos
from repositorios.repositorio_participantes import RepositorioParticipantes


class TestRepositorios(unittest.TestCase):

    def setUp(self):
        self.catalogo = CatalogoEventos()
        self.repositorio = RepositorioParticipantes()

        self.evento = Exposicao(
            "Exposição",
            date(2099, 12, 20),
            2,
            10
        )

        self.participante = Participante(
            100,
            "João",
            "joao@email.com",
            "71999999999"
        )

    def test_cadastrar_evento(self):
        self.catalogo.cadastrar_evento(self.evento)

        resultado = self.catalogo.buscar_evento(self.evento.id)

        self.assertIs(resultado, self.evento)

    def test_buscar_evento_inexistente(self):
        resultado = self.catalogo.buscar_evento(-1)

        self.assertIsNone(resultado)

    def test_impedir_evento_duplicado(self):
        self.catalogo.cadastrar_evento(self.evento)

        outro_evento = Exposicao(
            "Outro Evento",
            date(2099, 12, 20),
            1,
            5
        )

        # Simula um evento com o mesmo identificador.
        outro_evento._id = self.evento.id

        with self.assertRaises(ValueError):
            self.catalogo.cadastrar_evento(outro_evento)

    def test_cadastrar_participante(self):
        self.repositorio.cadastrar_participante(
            self.participante
        )

        resultado = self.repositorio.buscar_participante(100)

        self.assertIs(resultado, self.participante)

    def test_buscar_participante_inexistente(self):
        resultado = self.repositorio.buscar_participante(-1)

        self.assertIsNone(resultado)

    def test_impedir_participante_duplicado(self):
        self.repositorio.cadastrar_participante(
            self.participante
        )

        outro_participante = Participante(
            100,
            "Maria",
            "maria@email.com",
            "71988888888"
        )

        with self.assertRaises(ValueError):
            self.repositorio.cadastrar_participante(
                outro_participante
            )


if __name__ == "__main__":
    unittest.main()
