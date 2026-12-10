from eventos.evento import Evento
from eventos.exposicao import Exposicao
from eventos.musical import Musical
from eventos.oficina import Oficina
from repositorios.catalogo_eventos import CatalogoEventos
from inscricao import Inscricao
from participante import Participante
from repositorios.repositorio_participantes import RepositorioParticipantes
from interface import Interface

catalogo = CatalogoEventos()
participantes = RepositorioParticipantes()
interface = Interface(catalogo, participantes)
interface.iniciar_sessao()
