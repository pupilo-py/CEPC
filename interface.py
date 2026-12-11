from datetime import date
from eventos.evento import Evento
from eventos.exposicao import Exposicao
from eventos.musical import Musical
from eventos.oficina import Oficina
from repositorios.catalogo_eventos import CatalogoEventos
from participante import Participante
from repositorios.repositorio_participantes import RepositorioParticipantes


class Interface:
    _menu = {
        "sessao": (
            "\n------- PERFIL -------\n"
            "0 - Sair\n"
            "1 - Administrador\n"
            "2 - Participante\n"
            "3 - Visitante\n"
            "--------------------\n"
            "Escolha o perfil: "
        ),

        "adm": (
            "\n--------- ADM ---------\n"
            "0 - Sair\n"
            "1 - Cadastrar Evento\n"
            "2 - Listar Eventos\n"
            "3 - Detalhar Evento\n"
            "4 - Cadastrar Usuário\n"
            "5 - Listar Usuários Cadastrados\n"
            "6 - Listar Inscrições em Evento\n"
            "7 - Cancelar Inscrição em Evento\n"
            "8 - Verificar Custo Estimado de Evento\n"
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
            "3 - Inscrever-se em Evento\n"
            "4 - Listar Incrições\n"
            "5 - Cancelar Inscrição\n"
            "6 - Acessar Transmissão de Evento\n"
            "------------------------\n"
            "Opção: "
        ),

        "cadastro": (
            "\n----- Cadastrar? -----\n"
            "0 - Não\n"
            "1 - Sim\n"
            "------------------------\n"
            "Opção: "
        ),

        "visitante": (
            "\n----- VISITANTE -----\n"
            "0 - Sair\n"
            "1 - Listar Eventos\n"
            "2 - Detalhar Evento\n"
            "------------------------\n"
            "Opção: "
        )
    }

    def __init__(self, catalogo: CatalogoEventos, participantes: RepositorioParticipantes, senha: str = "admin") -> None:
        self._catalogo = catalogo
        self._participantes = participantes
        self._senha = senha

    def iniciar_sessao(self) -> None:
        while (opcao := self._ler_inteiro(self._menu["sessao"])) != 0:

            if opcao == 1:
                if self._autorizar_administrador():
                    self._menu_administrador()

            elif opcao == 2:
                codigo = self._ler_inteiro("Código do participante: ")
                participante = self._participantes.buscar_participante(codigo)
                
                if participante is None:
                    if self._ler_inteiro(self._menu["cadastro"]) != 1:
                        continue

                    if not self._autorizar_administrador():
                        continue

                    self._cadastrar_participante(codigo)
                    participante = self._participantes.buscar_participante(codigo)

                if participante is not None:
                    self._menu_participante(participante)

            elif opcao == 3:
                self._menu_visitante()

    def _menu_administrador(self) -> None:
        while (opcao := self._ler_inteiro(self._menu["adm"])) != 0:

            if opcao == 1:
                novo_evento: Evento | None = None
                tipo_evento = self._ler_inteiro(self._menu["eventos"])
                
                if tipo_evento == 1:
                    novo_evento = Exposicao("HSM", date.today(), 6, 12, 4, 40)
                
                elif tipo_evento == 2:
                    novo_evento = Musical("HSM", date.today(), "POP", 6, input("Link?[Vazio = Não]: "), 3, 40)

                elif tipo_evento == 3:
                    novo_evento = Oficina("HSM", date.today(), "Cinema", "João Victor", 3, 4, 40)

                if novo_evento is not None:
                    self._catalogo.cadastrar_evento(novo_evento)
            
            elif opcao == 2:
                print("\n--------Eventos--------")
                print(self._catalogo.listar_eventos())
            
            elif opcao == 3:
                if (evento := self._catalogo.buscar_evento(self._ler_inteiro("\nID do Evento: "))) is not None:
                    categoria = evento.__class__.__name__
                    representacao = evento.__repr__()
                    detalhes = representacao.replace(f"[{evento.id}]", categoria)
                    print(f"\n{detalhes}")

            elif opcao == 4:
                self._cadastrar_participante()

            elif opcao == 5:
                print("\n-----Participantes-----")
                print(self._participantes.listar_participantes())

            elif opcao == 6:
                if (evento := self._catalogo.buscar_evento(self._ler_inteiro("\nID do Evento: "))) is not None:
                    print("\n--------Inscrições--------")
                    print(evento.listar_inscricoes())

            elif opcao == 7:
                if (evento := self._catalogo.buscar_evento(self._ler_inteiro("\nID do Evento: "))) is not None:
                    inscricao_id = self._ler_inteiro("\nID da Inscrição: ")
                    evento.cancelar_inscricao(inscricao_id)

            elif opcao == 8:
                if (evento := self._catalogo.buscar_evento(self._ler_inteiro("\nID do Evento: "))) is not None:
                    print(f"\nCusto Estimado de {evento.titulo}: R${evento.custo_estimado:.2f}")

    def _menu_participante(self, participante: Participante) -> None:
        while (opcao := self._ler_inteiro(self._menu["participante"])) != 0:

            if opcao == 1:
                print("\n--------Eventos--------")
                print(self._catalogo.listar_eventos())
            
            elif opcao == 2:
                if (evento := self._catalogo.buscar_evento(self._ler_inteiro("\nID do Evento: "))) is not None:
                    categoria = evento.__class__.__name__
                    representacao = evento.__repr__()
                    detalhes = representacao.replace(f"[{evento.id}]", categoria)
                    print(f"\n--------{categoria}--------")
                    print(f"\n{detalhes}")

            elif opcao == 3:
                if (evento := self._catalogo.buscar_evento(self._ler_inteiro("\nID do Evento: "))) is not None:
                    participante.realizar_inscricao(evento)

            elif opcao == 4:
                print("\n--------Inscrições--------")
                print(participante.listar_inscricoes())

            elif opcao == 5:
                if (evento := self._catalogo.buscar_evento(self._ler_inteiro("\nID do Evento: "))) is not None:
                    participante.cancelar_inscricao(evento)

            elif opcao == 6:
                if (evento := self._catalogo.buscar_evento(self._ler_inteiro("\nID do Evento: "))) is not None:
                    if isinstance(evento, Musical) and participante.esta_inscrito(evento):
                        if evento.link_transmissao:
                            print(f"\nAcesse: {evento.link_transmissao}")

    def _menu_visitante(self) -> None:
        while (opcao := self._ler_inteiro(self._menu["visitante"])) != 0:
            if opcao == 1:
                print("\n--------Eventos--------")
                print(self._catalogo.listar_eventos())
            
            elif opcao == 2:
                if (evento := self._catalogo.buscar_evento(self._ler_inteiro("\nID do Evento: "))) is not None:
                    categoria = evento.__class__.__name__
                    representacao = evento.__repr__()
                    detalhes = representacao.replace(f"[{evento.id}]", categoria)
                    print(f"\n--------{categoria}--------")
                    print(f"\n{detalhes}")

    def _autorizar_administrador(self) -> bool:
        while (senha := input("Senha do administrador (ou Enter para cancelar): ")) != "":
            if senha == self._senha:
                return True
            
            print("Senha inválida.")
        return False
    
    def _cadastrar_participante(self, codigo: int | None = None) -> None:
        id_participante = codigo if codigo is not None else self._ler_inteiro("ID: ")
        novo_participante = Participante(
            id_participante,
            input("Nome: "),
            input("Email: "),
            input("Telefone: ")
        )

        self._participantes.cadastrar_participante(novo_participante)

    def _ler_inteiro(self, mensagem: str) -> int:
        while True:
            try:
                return int(input(mensagem))
            except ValueError:
                print("Digite um número inteiro válido.")
