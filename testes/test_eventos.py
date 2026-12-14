
import unittest
from datetime import date

from eventos.exposicao import Exposicao
from eventos.musical import Musical
from eventos.oficina import Oficina


class TestEventos(unittest.TestCase):

    def test_criar_exposicao(self):
        evento = Exposicao(
            "Exposição de Arte",
            date(2027, 12, 20),
            2,
            10,
            capacidade_maxima=50
        )

        self.assertEqual(evento.titulo, "Exposição de Arte")
        self.assertEqual(evento.quantidade_salas, 2)
        self.assertEqual(evento.quantidade_obras, 10)

    def test_custo_exposicao(self):
        evento = Exposicao(
            "Exposição",
            date(2027, 12, 20),
            2,
            10
        )

        self.assertEqual(evento.custo_estimado, 2000.0)

    def test_criar_musical(self):
        evento = Musical(
            "Show",
            date(2027, 12, 20),
            "Rock",
            3
        )

        self.assertEqual(evento.estilo_musical, "Rock")
        self.assertEqual(evento.quantidade_artistas, 3)

    def test_custo_musical(self):
        evento = Musical(
            "Show",
            date(2027, 12, 20),
            "Rock",
            3
        )

        self.assertEqual(evento.custo_estimado, 2400.0)

    def test_criar_oficina(self):
        evento = Oficina(
            "Oficina Python",
            date(2027, 12, 20),
            "Programação",
            "Carlos",
            5
        )

        self.assertEqual(evento.tema, "Programação")
        self.assertEqual(evento.nome_instrutor, "Carlos")
        self.assertEqual(evento.horas_atividades_praticas, 5)

    def test_custo_oficina(self):
        evento = Oficina(
            "Oficina Python",
            date(2027, 12, 20),
            "Programação",
            "Carlos",
            5
        )

        self.assertEqual(evento.custo_estimado, 600.0)

    def test_rejeitar_titulo_vazio(self):
        with self.assertRaises(ValueError):
            Exposicao(
                "",
                date(2027, 12, 20),
                2,
                10
            )

    def test_rejeitar_capacidade_negativa(self):
        with self.assertRaises(ValueError):
            Exposicao(
                "Exposição",
                date(2027, 12, 20),
                2,
                10,
                capacidade_maxima=-1
            )


if __name__ == "__main__":
    unittest.main()
