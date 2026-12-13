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
            "Sair",
            "Administrador",
            "Participante",
            "Visitante",
        ),

        "administrador": (
            "Sair",
            "Cadastrar Evento",
            "Listar Eventos",
            "Detalhar Evento",
            "Cadastrar Usuário",
            "Listar Usuários Cadastrados",
            "Listar Inscrições em Evento",
            "Cancelar Inscrição em Evento",
            "Verificar Custo Estimado de Evento",
        ),

        "eventos": (
            "Sair",
            "Exposição",
            "Musical",
            "Oficina",
        ),

        "participante": (
            "Sair",
            "Listar Eventos",
            "Detalhar Evento",
            "Inscrever-se em Evento",
            "Listar Inscrições",
            "Cancelar Inscrição",
        ),

        "cadastro": (
            "Não",
            "Sim"
        ),

        "visitante": (
            "Sair",
            "Listar Eventos",
            "Detalhar Evento"
        )
    }
    _tipos_eventos = {1: Exposicao, 2: Musical, 3: Oficina}

    def __init__(self, catalogo: CatalogoEventos, participantes: RepositorioParticipantes, senha: str = "admin") -> None:
        self._catalogo = catalogo
        self._participantes = participantes
        self._senha = senha
        self._menu = {chave: self._formatar_menu(chave.upper(), opcoes) for chave, opcoes in self._menu.items()}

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
        while (opcao := self._ler_inteiro(self._menu["administrador"])) != 0:

            if opcao == 1:
                self._cadastrar_evento(self._ler_inteiro(self._menu["eventos"]))
            
            elif opcao == 2:
                self._exibir_bloco("Eventos", self._catalogo.listar_eventos())
            
            elif opcao == 3:
                if (evento := self._ler_evento()) is not None:
                    self._detalhar_evento(evento, True)

            elif opcao == 4:
                self._cadastrar_participante()

            elif opcao == 5:
                self._exibir_bloco("Participantes", self._participantes.listar_participantes(), "Nenhum participante cadastrado.")

            elif opcao == 6:
                if (evento := self._ler_evento()) is not None:
                    self._exibir_bloco(f"Inscrições - {evento.titulo}", evento.listar_inscricoes(), "Nenhuma inscrição ativa neste evento.")

            elif opcao == 7:
                if (evento := self._ler_evento()) is not None:
                    inscricao_id = self._ler_inteiro("\nID da Inscrição: ")
                    inscricao = evento.inscricoes.get(inscricao_id)
                    
                    if inscricao is not None and inscricao.ativa:
                        evento.cancelar_inscricao(inscricao_id)
                        print("\nInscrição cancelada com sucesso.")
                    else:
                        print("\nInscrição ativa não encontrada neste evento.")
                

            elif opcao == 8:
                if (evento := self._ler_evento()) is not None:
                    print(f"\nCusto Estimado de {evento.titulo}: R${evento.custo_estimado:.2f}")

    def _menu_participante(self, participante: Participante) -> None:
        while (opcao := self._ler_inteiro(self._menu["participante"])) != 0:

            if opcao == 1:
                self._exibir_bloco("Eventos", self._catalogo.listar_eventos())
            
            elif opcao == 2:
                if (evento := self._ler_evento()) is not None:
                    self._detalhar_evento(evento, participante.esta_inscrito(evento))

            elif opcao == 3:
                if (evento := self._ler_evento()) is not None:
                    try:
                        participante.realizar_inscricao(evento)
                    
                    except ValueError as erro:
                        print(f"\nNão foi possível realizar a inscrição: {erro}")
                    
                    else:
                        print("\nInscrição realizada com sucesso.")

            elif opcao == 4:
                self._exibir_bloco("Inscrições", participante.listar_inscricoes(), "Você não possui inscrições ativas.")

            elif opcao == 5:
                if (evento := self._ler_evento()) is not None:    
                    if participante.esta_inscrito(evento):
                        participante.cancelar_inscricao(evento)
                        print("\nInscrição cancelada com sucesso.")
                    
                    else:
                        print("\nVocê não possui inscrição ativa neste evento.")

    def _menu_visitante(self) -> None:
        while (opcao := self._ler_inteiro(self._menu["visitante"])) != 0:
            if opcao == 1:
                self._exibir_bloco("Eventos", self._catalogo.listar_eventos())
            
            elif opcao == 2:
                if (evento := self._ler_evento()) is not None:
                    self._detalhar_evento(evento)

    @staticmethod
    def _formatar_menu(titulo: str, opcoes: tuple[str, ...], prompt: str = "Opção: ") -> str:
        topo = f" {titulo} ".center(23, "-")
        corpo = "\n".join(f"{i} - {texto}" for i, texto in enumerate(opcoes))
        return f"\n{topo}\n{corpo}\n{'-' * len(topo)}\n{prompt}"

    @staticmethod
    def _exibir_bloco(titulo: str, conteudo: str, vazio: str | None = None) -> None:
        print(f"\n--------{titulo}--------")
        if conteudo:
            print(f"\n{conteudo}")
        elif vazio is not None:
            print(f"\n{vazio}")

    def _autorizar_administrador(self) -> bool:
        while (senha := input("Senha do administrador (ou Enter para cancelar): ")) != "":
            if senha == self._senha:
                return True
            
            print("Senha inválida.")
        return False

    def _cadastrar_evento(self, tipo_evento: int) -> None:
        if self._tipos_eventos.get(tipo_evento) is None:
            return

        try:
            titulo = input("Título: ")
            data_realizacao = date.fromisoformat(input("Data de realização (AAAA-MM-DD): ").strip())
            duracao = self._ler_inteiro_opcional("Duração em horas [Enter = 0]: ")
            capacidade_maxima = self._ler_inteiro_opcional("Capacidade máxima [Enter = 0]: ")

            if tipo_evento == 1:
                especificos: tuple = (
                    int(input("Quantidade de salas: ")),
                    int(input("Quantidade de obras: ")),
                )
            elif tipo_evento == 2:
                especificos = (
                    input("Estilo musical: "),
                    int(input("Quantidade de artistas: ")),
                    input("Link de transmissão [Enter = Não]: "),
                )
            else:
                especificos = (
                    input("Tema: "),
                    input("Nome do instrutor: "),
                    int(input("Horas de atividades práticas: ")),
                )

            novo_evento: Evento = self._tipos_eventos[tipo_evento](titulo, data_realizacao, *especificos, duracao, capacidade_maxima)
            self._catalogo.cadastrar_evento(novo_evento)

        except ValueError as erro:
            print(f"\nErro ao cadastrar evento: {erro}")
        else:
            print(f"\nEvento cadastrado com sucesso (ID {novo_evento.id}).")
    
    def _detalhar_evento(self, evento: Evento, autorizado: bool = False) -> None:
        visualizar_link = isinstance(evento, Musical) and evento.tem_link and autorizado
        representacao = evento._formatar_detalhes() if visualizar_link else repr(evento)
        categoria = evento.__class__.__name__
        detalhes = representacao.replace(f"[{evento.id}]", categoria, 1)
        self._exibir_bloco(categoria, detalhes)
    
    def _cadastrar_participante(self, codigo: int | None = None) -> None:
        id_participante = codigo if codigo is not None else self._ler_inteiro("ID: ")
        nome = input("Nome: ")
        email = input("Email: ")
        telefone = input("Telefone: ")

        try:
            novo_participante = Participante(id_participante, nome, email, telefone)
            self._participantes.cadastrar_participante(novo_participante)
        
        except ValueError as erro:
            print(f"\nErro ao cadastrar participante: {erro}")
        
        else:
            print("\nParticipante cadastrado com sucesso.")
    
    def _ler_inteiro(self, mensagem: str) -> int:
        while True:
            try:
                return int(input(mensagem))
            except ValueError:
                print("Digite um número inteiro válido.")

    def _ler_inteiro_opcional(self, mensagem: str) -> int:
        texto = input(mensagem).strip()
        return int(texto) if texto else 0

    def _ler_evento(self) -> Evento | None:
        evento = self._catalogo.buscar_evento(self._ler_inteiro("\nID do Evento: "))
        if evento is None:
            print("\nEvento não encontrado.")
        return evento
