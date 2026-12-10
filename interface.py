from eventos.evento import Evento
from eventos.exposicao import Exposicao
from eventos.musical import Musical
from eventos.oficina import Oficina
from repositorios.catalogo_eventos import CatalogoEventos
from inscricao import Inscricao
from participante import Participante
from repositorios.repositorio_participantes import RepositorioParticipantes


class Interface:
    _menu = {
        "sessao": (
            "\n------- PERFIL -------\n"
            "0 - Sair\n"
            "1 - Administrador\n"
            "2 - Participante\n"
            "--------------------\n"
            "Escolha o perfil: "
        ),

        "adm": (
            "\n--------- ADM ---------\n"
            "0 - Sair\n"
            "1 - Cadastrar Evento\n"
            "2 - Listar Eventos\n"
            "3 - Detalhar Evento\n"
            "4 - Listar Usuários Cadastrados\n"
            "-----------------------\n"
            "Opção: "
        ),

        "eventos": (
            "\n------- EVENTOS -------\n"
            "0 - Sair\n"
            "1 - Exposição\n"
            "2 - Musical\n"
            "3 - Oficina\n"
            "-----------------------\n"
            "Opção: "
        ),

        "participante": (
            "\n----- PARTICIPANTE -----\n"
            "0 - Sair\n"
            "1 - Listar Eventos\n"
            "2 - Detalhar Evento\n"
            "------------------------\n"
            "Opção: "
        ),

        "cadastro": (
            "\n----- Cadastrar? -----\n"
            "0 - Não\n"
            "1 - Sim\n"
            "------------------------\n"
            "Opção: "
        )
    }

    def __init__(self, catalogo: CatalogoEventos, participantes: RepositorioParticipantes, senha: str = "admin") -> None:
        self._catalogo = catalogo
        self._participantes = participantes
        self._senha = senha

    def iniciar_sessao(self) -> None:
        while (opcao := int(input(self._menu["sessao"]))) != 0:

            if opcao == 1:
                senha = input("Senha do administrador: ")
                
                if self._senha == senha:
                    self._menu_administrador()
                else:
                    print("Senha inválida.")

            elif opcao == 2:
                codigo = int(input("Código do participante: "))
                
                if not self._participantes._id_existe(codigo):
                    if int(input(self._menu["cadastro"])):
                        novo_participante = Participante(codigo, input("Nome: "), input("Email: "), input("Telefone: "))
                        self._participantes.cadastrar_participante(novo_participante)
                    else:
                        continue
                self._menu_participante()

    def _menu_administrador(self) -> None:
        while (opcao := int(input(self._menu["adm"]))) != 0:

            if opcao == 1:
                if (tipo_evento :=  int(input(self._menu["eventos"]))) == 1:

                    novo_evento = Exposicao("HSM", "10/12/2027", 6, 12, 4, 40)
                
                elif tipo_evento == 2:
                    novo_evento = Musical("HSM", "10/12/2027", "POP", 6, input("Link?[Vazio = Não]: "), 3, 40)

                elif tipo_evento == 3:
                    novo_evento = Oficina("HSM", "10/12/2027", "Cinema", "João Victor", 3, 4, 40)
                
                self._catalogo.cadastrar_evento(novo_evento)
            
            elif opcao == 2:
                print("\n--------Eventos--------")
                print(self._catalogo.listar_eventos())
            
            elif opcao == 3:
                evento = self._catalogo.buscar_evento(int(input("\nID do Evento: ")))
                categoria = evento.__class__.__name__
                representacao = evento.__repr__()
                detalhes = representacao.replace(f"[{evento.id}]", categoria)

                print(f"\n{detalhes}")

            elif opcao == 4:
                print("\n-----Participantes-----")
                print(self._participantes.listar_participantes())

    def _menu_participante(self) -> None:
        while (opcao := int(input(self._menu["participante"]))) != 0:

            if opcao == 1:
                print(self._catalogo.listar_eventos())
            
            elif opcao == 2:
                evento = self._catalogo.buscar_evento(int(input("\nID do Evento: ")))
                categoria = evento.__class__.__name__
                representacao = evento.__repr__()
                detalhes = representacao.replace(f"[{evento.id}]", categoria)

                print(f"\n{detalhes}")
