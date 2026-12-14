
import unittest
from datetime import date

from participante import Participante
from eventos.exposicao import Exposicao
from inscricao import Inscricao


class TestInscricoes(unittest.TestCase):

    def setUp(self):
        self.evento = Exposicao(
            "Exposição de Arte",
            date(2099, 12, 20),
            2,
            10,
            capacidade_maxima=2
        )

        self.participante = Participante(
            100,
            "João",
            "joao@email.com",
            "71999999999"
        )

    def test_realizar_inscricao(self):
        self.participante.realizar_inscricao(self.evento)

        self.assertTrue(
            self.participante.esta_inscrito(self.evento)
        )

        self.assertEqual(self.evento.numero_inscricoes, 1)

    def test_registrar_inscricao_no_evento(self):
        self.participante.realizar_inscricao(self.evento)

        inscricao = next(iter(self.evento.inscricoes.values()))

        self.assertIs(
            inscricao.participante,
            self.participante
        )

        self.assertIs(inscricao.evento, self.evento)

    def test_impedir_inscricao_duplicada(self):
        self.participante.realizar_inscricao(self.evento)

        with self.assertRaises(ValueError):
            self.participante.realizar_inscricao(self.evento)

        self.assertEqual(self.evento.numero_inscricoes, 1)

    def test_impedir_inscricao_sem_vagas(self):
        self.evento = Exposicao(
            "Evento Lotado",
            date(2099, 12, 20),
            2,
            10,
            capacidade_maxima=1
        )

        outro_participante = Participante(
            101,
            "Maria",
            "maria@email.com",
            "71988888888"
        )

        self.participante.realizar_inscricao(self.evento)

        with self.assertRaises(ValueError):
            outro_participante.realizar_inscricao(self.evento)

        self.assertEqual(self.evento.numero_inscricoes, 1)

    def test_cancelar_inscricao(self):
        self.participante.realizar_inscricao(self.evento)

        self.participante.cancelar_inscricao(self.evento)

        self.assertFalse(
            self.participante.esta_inscrito(self.evento)
        )

        self.assertEqual(self.evento.numero_inscricoes, 0)

    def test_liberar_vaga_apos_cancelamento(self):
        self.participante.realizar_inscricao(self.evento)

        self.participante.cancelar_inscricao(self.evento)

        self.assertTrue(self.evento.possui_vagas())
        self.assertEqual(self.evento.vagas_disponiveis(), 2)

    def test_nova_inscricao_apos_cancelamento(self):
        self.participante.realizar_inscricao(self.evento)

        self.participante.cancelar_inscricao(self.evento)

        self.participante.realizar_inscricao(self.evento)

        self.assertTrue(
            self.participante.esta_inscrito(self.evento)
        )

        self.assertEqual(self.evento.numero_inscricoes, 1)

    def test_rejeitar_data_posterior_ao_evento(self):
        with self.assertRaises(ValueError):
            Inscricao(
                self.participante,
                self.evento,
                date(2100, 1, 1)
            )


if __name__ == "__main__":
    unittest.main()
