# CEPC

**Sistema de Gerenciamento de Eventos Culturais**

O CEPC é uma aplicação de terminal para gerenciamento de eventos culturais. O sistema permite cadastrar e consultar eventos de diferentes categorias, gerenciar participantes e inscrições e consultar estimativas de custos de produção.

## 1. Especificação do ambiente colaborativo

### 1.1. Ferramentas utilizadas

| Ferramenta | Finalidade |
|---|---|
| Visual Studio Code | Ambiente de desenvolvimento e edição do código-fonte. |
| Git | Controle de versões do projeto. |
| GitHub Desktop | Gerenciamento local do repositório e das operações de versionamento. |
| GitHub | Hospedagem do repositório remoto e sincronização do projeto. |
| PlantUML | Elaboração dos diagramas UML e sequenciais. |
| Google Gemini | Apoio na resolução de dúvidas e identificação de questões pendentes. |
| ChatGPT | Apoio na avaliação do projeto e produção de testes automatizados. |

### 1.2. Organização do trabalho compartilhado

O projeto foi desenvolvido individualmente, seguindo uma abordagem incremental.

Inicialmente, foram identificadas e estruturadas as classes fundamentais do domínio: `Participante`, `Evento`, `Exposicao`, `Musical`, `Oficina` e `Inscricao`. A implementação avançou progressivamente, com a identificação das necessidades que surgiam durante o desenvolvimento, levando à criação de `CatalogoEventos` e `RepositorioParticipantes`, responsáveis pelo gerenciamento dos eventos e participantes, respectivamente.

Após a conclusão da estrutura principal, o desenvolvimento foi direcionado à construção da interface, responsável por integrar e disponibilizar as funcionalidades implementadas.

Inicialmente, a sequência de desenvolvimento foi definida com base na avaliação das necessidades e dependências do próprio sistema, sem seguir rigidamente a distribuição dos Sprints. Isso resultou na conclusão antecipada de alguns itens e na implementação de funcionalidades previstas para etapas posteriores.

Após essa estruturação inicial, o desenvolvimento passou a ser acompanhado conforme a organização dos Sprints. Nesse momento, parte significativa das funcionalidades já estava implementada, alcançando o início do Sprint 4, com itens previstos para o Sprint 5 também já produzidos.

As atividades restantes foram concluídas com base nesse acompanhamento. Posteriormente, foi identificada a necessidade de considerar as histórias de usuário apresentadas no terceiro documento de referência, que não haviam sido contempladas inicialmente. Essas histórias foram incorporadas após a conclusão dos Sprints, complementando a implementação do sistema.

### 1.3. Controle de versões

O controle de versões foi realizado por meio do Git, com commits efetuados ao término de cada Sprint, desconsiderando as alterações posteriores destinadas à lapidação final do projeto.

Todos os commits foram realizados diretamente na branch principal (`main`), sem a utilização de branches secundárias para o desenvolvimento isolado de funcionalidades.

### 1.4. Procedimentos de integração

O desenvolvimento do código foi realizado no Visual Studio Code, enquanto o gerenciamento do versionamento foi conduzido pelo GitHub Desktop, utilizando a integração com Git.

Após a implementação das alterações e o registro dos respectivos commits, as modificações eram sincronizadas com o repositório remoto hospedado no GitHub.

### 1.5. Acompanhamento do desenvolvimento

O acompanhamento das atividades foi realizado com o auxílio do Google Gemini, utilizado para identificar itens ainda pendentes de implementação com base nos documentos de planejamento do projeto.

As indicações fornecidas eram posteriormente verificadas por meio da consulta direta aos arquivos originais, mantendo o acompanhamento fundamentado nos requisitos e nas histórias de usuário estabelecidos.

## 2. Requisitos

- Python 3.12.3.

### 2.1. Dependências

O projeto utiliza exclusivamente módulos da biblioteca padrão do Python e módulos internos da própria aplicação. Portanto, não é necessário instalar pacotes externos nem executar um comando `pip install` para utilizar o sistema.

## 3. Execução

A partir do diretório raiz do projeto, execute:

```bash
python main.py
```

O arquivo `main.py` inicializa o catálogo de eventos, o repositório de participantes e a interface da aplicação.

## 4. Funcionalidades

O CEPC oferece três perfis de acesso: Administrador, Participante e Visitante, cada um com funcionalidades específicas.

### 4.1. Administrador

O perfil administrativo permite gerenciar os eventos e participantes cadastrados no sistema, além de acompanhar as inscrições e os custos estimados dos eventos.

Suas funcionalidades incluem:

- **Cadastrar eventos:** permite registrar eventos nas categorias Exposição, Musical e Oficina, informando seus dados gerais e específicos.
- **Listar eventos:** apresenta os eventos cadastrados, organizados cronologicamente.
- **Detalhar eventos:** disponibiliza informações completas sobre um evento, incluindo o link de transmissão de apresentações musicais quando disponível.
- **Cadastrar participantes:** permite registrar novos participantes e seus dados de identificação e contato.
- **Listar participantes:** apresenta os participantes cadastrados.
- **Listar inscrições:** permite consultar as inscrições ativas de um determinado evento.
- **Cancelar inscrições:** permite cancelar inscrições vinculadas a um evento, liberando a respectiva vaga.
- **Consultar custos estimados:** apresenta a estimativa de custo de produção de cada evento, conforme sua categoria e seus atributos específicos.

### 4.2. Participante

O perfil de participante permite consultar a programação de eventos e gerenciar suas próprias inscrições.

Suas funcionalidades incluem:

- **Consultar eventos:** permite visualizar a programação disponível, organizada cronologicamente.
- **Detalhar eventos:** apresenta as informações de um evento e, quando o participante possui inscrição ativa, permite visualizar o link de transmissão de um evento musical, caso esteja disponível.
- **Realizar inscrições:** permite inscrever-se em eventos que possuam vagas disponíveis, respeitando a restrição de uma única inscrição ativa por participante em cada evento.
- **Listar inscrições:** apresenta as inscrições ativas do participante.
- **Cancelar inscrições:** permite cancelar uma inscrição própria, liberando a vaga correspondente e preservando o registro histórico no evento.

### 4.3. Visitante

O perfil de visitante permite consultar a programação de eventos sem realizar operações administrativas ou inscrições.

Suas funcionalidades incluem:

- **Listar eventos:** permite visualizar os eventos cadastrados, organizados cronologicamente.
- **Detalhar eventos:** permite consultar as informações dos eventos, sem acesso aos links restritos de transmissão.

## 5. Regras de funcionamento

### 5.1. Inscrições e controle de capacidade

Cada inscrição estabelece uma associação entre um participante e um evento, possuindo identificador, data de inscrição e estado de atividade.

O sistema estabelece as seguintes regras:

- Um participante não pode manter mais de uma inscrição ativa no mesmo evento pelo fluxo de inscrição disponibilizado na aplicação.
- Uma inscrição somente pode ser realizada quando houver vagas disponíveis.
- A ocupação do evento considera exclusivamente as inscrições ativas.
- O cancelamento altera o estado da inscrição para inativo e libera a respectiva vaga.
- Inscrições canceladas permanecem registradas no dicionário de inscrições do evento, preservando seu histórico.
- A data da inscrição não pode ser posterior à data de realização do evento.

### 5.2. Acesso às transmissões

Eventos da categoria Musical podem possuir um link de transmissão, cujo preenchimento é opcional.

O acesso ao endereço é restrito ao administrador e aos participantes que possuam inscrição ativa no respectivo evento. Visitantes e participantes sem inscrição ativa podem consultar os detalhes do evento, mas não têm acesso ao endereço de transmissão.

### 5.3. Estimativa de custos

O cálculo do custo estimado é realizado de maneira específica para cada categoria de evento:

| Categoria | Regra de cálculo |
|---|---|
| Exposição | Quantidade de salas × R$ 500,00 + quantidade de obras × R$ 100,00 |
| Musical | Quantidade de artistas × R$ 800,00 |
| Oficina | Horas de atividades práticas × R$ 120,00 |

Os valores são estimativas calculadas com base nos atributos específicos de cada modalidade de evento.

## 6. Estrutura do projeto

```text
CEPC/
├── documentos/
│   ├── 01.enunciado.pdf
│   ├── 02.backlog.pdf
│   ├── 03.historias.pdf
│   ├── cepc_product_backlog.pdf
│   ├── diagrama_classes.puml
│   ├── diagrama_sequencial_administrador.puml
│   ├── diagrama_sequencial_participante.puml
|   ├── diagrama_sequencial_visitante.puml
│   ├── diagramas.pdf
│   ├── historico_desenvolvimento.pdf
│   └── resultado_testes.txt
├── eventos/
│   ├── evento.py
│   ├── exposicao.py
│   ├── musical.py
│   └── oficina.py
├── repositorios/
│   ├── catalogo_eventos.py
│   └── repositorio_participantes.py
├── testes/
│   ├── __init__.py
│   ├── test_eventos.py
│   ├── test_inscricoes.py
│   └── test_repositorios.py
├── inscricao.py
├── interface.py
├── main.py
├── participante.py
├── README.md
├── LICENSE
└── .gitattributes
```

### 6.1. Organização dos módulos

- **`eventos/`:** contém a classe-base `Evento` e suas especializações `Exposicao`, `Musical` e `Oficina`.
- **`repositorios/`:** contém `CatalogoEventos` e `RepositorioParticipantes`, responsáveis pelo gerenciamento das respectivas entidades.
- **`inscricao.py`:** implementa a entidade `Inscricao` e seu ciclo de atividade e cancelamento.
- **`participante.py`:** implementa a entidade `Participante` e suas operações relacionadas às inscrições.
- **`interface.py`:** contém os menus, entradas, consultas e operações disponibilizadas aos perfis de acesso.
- **`main.py`:** inicializa os componentes e inicia a aplicação.
- **`documentos/`:** reúne o diagrama UML, suas exportações e os documentos de referência do projeto.

## 7. Acesso administrativo

Na configuração atual, a senha padrão do administrador é `admin`. Essa senha é definida como valor padrão no construtor da classe `Interface`, utilizado na inicialização da aplicação.

Essa configuração destina-se à execução demonstrativa do projeto e não deve ser considerada um mecanismo de autenticação adequado para ambientes de produção.

## 8. Armazenamento

O sistema utiliza estruturas de dados em memória para armazenar os eventos, participantes e inscrições durante sua execução.

Dessa forma, os dados são mantidos enquanto a aplicação permanece em funcionamento, não havendo persistência entre execuções.

## 9. Autoria e licença

**Desenvolvimento:** João Victor dos Santos Silva.

O projeto está distribuído sob a licença MIT. Consulte o arquivo `LICENSE` para obter os termos completos de utilização.
