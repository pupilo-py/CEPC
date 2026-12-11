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
                self._cadastrar_evento(self._ler_inteiro(self._menu["eventos"]))
            
            elif opcao == 2:
                print("\n--------Eventos--------")
                print(self._catalogo.listar_eventos())
            
            elif opcao == 3:
                if (evento := self._catalogo.buscar_evento(self._ler_inteiro("\nID do Evento: "))) is not None:
                    self._detalhar_evento(evento, True)
                else:
                    print("\nEvento não encontrado.")

            elif opcao == 4:
                self._cadastrar_participante()

            elif opcao == 5:
                print("\n-----Participantes-----")
                listagem = self._participantes.listar_participantes()
                print(listagem if listagem else "\nNenhum participante cadastrado.")

            elif opcao == 6:
                if (evento := self._catalogo.buscar_evento(self._ler_inteiro("\nID do Evento: "))) is not None:
                    print(f"\n--------Inscrições - {evento.titulo}--------")
                    inscricoes = evento.listar_inscricoes()
                    print(inscricoes if inscricoes else "\nNenhuma inscrição ativa neste evento.")
                
                else:
                    print("\nEvento não encontrado.")

            elif opcao == 7:
                if (evento := self._catalogo.buscar_evento(self._ler_inteiro("\nID do Evento: "))) is not None:
                    inscricao_id = self._ler_inteiro("\nID da Inscrição: ")
                    inscricao = evento.inscricoes.get(inscricao_id)
                    
                    if inscricao is not None and inscricao.ativa:
                        evento.cancelar_inscricao(inscricao_id)
                        print("\nInscrição cancelada com sucesso.")
                    else:
                        print("\nInscrição ativa não encontrada neste evento.")
                
                else:
                    print("\nEvento não encontrado.")

            elif opcao == 8:
                if (evento := self._catalogo.buscar_evento(self._ler_inteiro("\nID do Evento: "))) is not None:
                    print(f"\nCusto Estimado de {evento.titulo}: R${evento.custo_estimado:.2f}")
                else:
                    print("\nEvento não encontrado.")

    def _menu_participante(self, participante: Participante) -> None:
        while (opcao := self._ler_inteiro(self._menu["participante"])) != 0:

            if opcao == 1:
                print("\n--------Eventos--------")
                print(self._catalogo.listar_eventos())
            
            elif opcao == 2:
                if (evento := self._catalogo.buscar_evento(self._ler_inteiro("\nID do Evento: "))) is not None:
                    self._detalhar_evento(evento, True if participante.esta_inscrito(evento) else False)
                else:
                    print("\nEvento não encontrado.")

            elif opcao == 3:
                if (evento := self._catalogo.buscar_evento(self._ler_inteiro("\nID do Evento: "))) is not None:
                    try:
                        participante.realizar_inscricao(evento)
                    
                    except ValueError as erro:
                        print(f"\nNão foi possível realizar a inscrição: {erro}")
                    
                    else:
                        print("\nInscrição realizada com sucesso.")
                else:
                    print("\nEvento não encontrado.")

            elif opcao == 4:
                print("\n--------Inscrições--------")
                inscricoes = participante.listar_inscricoes()
                print(inscricoes if inscricoes else "\nVocê não possui inscrições ativas.")

            elif opcao == 5:
                if (evento := self._catalogo.buscar_evento(self._ler_inteiro("\nID do Evento: "))) is not None:    
                    if participante.esta_inscrito(evento):
                        participante.cancelar_inscricao(evento)
                        print("\nInscrição cancelada com sucesso.")
                    
                    else:
                        print("\nVocê não possui inscrição ativa neste evento.")

                else:
                    print("\nEvento não encontrado.")

    def _menu_visitante(self) -> None:
        while (opcao := self._ler_inteiro(self._menu["visitante"])) != 0:
            if opcao == 1:
                print("\n--------Eventos--------")
                print(self._catalogo.listar_eventos())
            
            elif opcao == 2:
                if (evento := self._catalogo.buscar_evento(self._ler_inteiro("\nID do Evento: "))) is not None:
                    self._detalhar_evento(evento)
                else:
                    print("\nEvento não encontrado.")

    def _autorizar_administrador(self) -> bool:
        while (senha := input("Senha do administrador (ou Enter para cancelar): ")) != "":
            if senha == self._senha:
                return True
            
            print("Senha inválida.")
        return False

    def _cadastrar_evento(self, tipo_evento: int) -> None:
        if tipo_evento not in (1, 2, 3):
            return

        try:
            titulo = input("Título: ")
            data_texto = input("Data de realização (AAAA-MM-DD): ").strip()
            data_realizacao = date.fromisoformat(data_texto)

            duracao_texto = input("Duração em horas [Enter = 0]: ").strip()
            duracao = int(duracao_texto) if duracao_texto else 0

            capacidade_texto = input("Capacidade máxima [Enter = 0]: ").strip()
            capacidade_maxima = int(capacidade_texto) if capacidade_texto else 0

            novo_evento: Evento
            
            if tipo_evento == 1:
                salas = int(input("Quantidade de salas: "))
                obras = int(input("Quantidade de obras: "))
                
                novo_evento = Exposicao(
                    titulo,
                    data_realizacao,
                    salas,
                    obras,
                    duracao,
                    capacidade_maxima,
                )
            
            elif tipo_evento == 2:
                estilo = input("Estilo musical: ")
                artistas = int(input("Quantidade de artistas: "))
                link = input("Link de transmissão [Enter = Não]: ")
                
                novo_evento = Musical(
                    titulo,
                    data_realizacao,
                    estilo,
                    artistas,
                    link,
                    duracao,
                    capacidade_maxima,
                )

            else:
                tema = input("Tema: ")
                instrutor = input("Nome do instrutor: ")
                horas_praticas = int(input("Horas de atividades práticas: "))
                
                novo_evento = Oficina(
                    titulo,
                    data_realizacao,
                    tema,
                    instrutor,
                    horas_praticas,
                    duracao,
                    capacidade_maxima,
                )

            self._catalogo.cadastrar_evento(novo_evento)

        except ValueError as erro:
            print(f"\nErro ao cadastrar evento: {erro}")
        else:
            print(f"\nEvento cadastrado com sucesso (ID {novo_evento.id}).")
    
    def _detalhar_evento(self, evento: Evento, autorizado: bool = False) -> None:
            if isinstance(evento, Musical) and evento.tem_link and autorizado:
                representacao = evento._formatar_detalhes()
            else:
                representacao = repr(evento)
            
            categoria = evento.__class__.__name__
            detalhes = representacao.replace(f"[{evento.id}]", categoria, 1)

            print(f"\n--------{categoria}--------")
            print(f"\n{detalhes}")
    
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
