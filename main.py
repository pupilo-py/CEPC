from repositorios.catalogo_eventos import CatalogoEventos
from repositorios.repositorio_participantes import RepositorioParticipantes
from interface import Interface

catalogo = CatalogoEventos()
participantes = RepositorioParticipantes()
interface = Interface(catalogo, participantes)
interface.iniciar_sessao()
