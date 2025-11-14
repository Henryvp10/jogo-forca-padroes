
---

## 4️⃣ RESUMO.md (estudo teórico + justificativas)

Aqui vai um modelo bem alinhado com o que o professor pediu:

```markdown
# RESUMO – Estudo e Aplicação de Padrões de Projeto no Jogo da Forca

## 1. Introdução

Este documento apresenta um resumo técnico dos principais padrões de projeto utilizados na implementação de um **Jogo da Forca** em Python. O estudo teórico foi baseado no material da plataforma Refactoring.Guru, complementado pela aplicação prática no código-fonte da aplicação.

O objetivo é demonstrar:
- compreensão dos padrões de projeto,
- adequação dos padrões ao problema proposto,
- benefícios arquiteturais obtidos com sua utilização.

Foram aplicados os seguintes padrões:
- **Singleton**
- **Strategy**
- **Factory Method**
- **Observer**
- **State**

---

## 2. Padrão Singleton

### 2.1. Visão geral teórica

O padrão **Singleton** pertence ao grupo de padrões **criacionais**. Seu objetivo é garantir que exista **apenas uma instância** de uma determinada classe em toda a aplicação, fornecendo um **ponto de acesso global** para esse objeto.

Ele é comumente utilizado para:
- gerenciar configurações globais,
- acesso centralizado a recursos compartilhados,
- objetos que representem contexto de aplicação.

Entre suas vantagens:
- controle centralizado de configuração,
- facilidade de acesso à instância única.

Como trade-off, o acesso global pode, em alguns casos, aproximar-se da ideia de "variável global", exigindo uso consciente.

### 2.2. Aplicação no projeto

- **Arquivo:** `config.py`
- **Classe:** `Config`

No jogo da forca, o Singleton foi utilizado para centralizar as **configurações globais** do jogo, como:
- `max_errors` – número máximo de erros permitidos,
- `enable_tips` – configuração que poderia ativar dicas,
- `default_word_mode` – modo padrão de seleção de palavras.

A classe `Config` é criada com um metaclasse (`_SingletonMeta`) que garante que apenas uma instância seja criada, independentemente de quantas vezes `Config()` seja chamado.

### 2.3. Benefícios no contexto do projeto

- Evita duplicação de configurações em diferentes partes do código.
- Facilita ajustes futuros de parâmetros (por exemplo, alterar o limite de erros) em um único ponto.
- Garante consistência de comportamento em toda a aplicação.

Sem o Singleton, seria necessário:
- passar valores de configuração como parâmetros em várias funções e classes, ou
- depender de variáveis globais menos estruturadas.

---

## 3. Padrão Strategy

### 3.1. Visão geral teórica

O padrão **Strategy** faz parte do grupo de padrões **comportamentais**. Sua finalidade é **encapsular algoritmos ou comportamentos intercambiáveis** por meio de uma interface comum, permitindo alterar a estratégia utilizada em tempo de execução sem modificar o código cliente.

Em outras palavras, em vez de ter vários `if/else` espalhados para escolher comportamentos, o padrão Strategy organiza essas variações em classes separadas, todas seguindo o mesmo contrato.

Vantagens:
- facilita a extensão (novas estratégias podem ser adicionadas sem alterar código existente),
- reduz condicionais complexas,
- melhora a legibilidade e organização.

### 3.2. Aplicação no projeto

- **Arquivo:** `word_provider.py`
- **Interface:** `WordProvider`
- **Strategies concretas:**
  - `SimpleRandomWordProvider`
  - `CategoryWordProvider`
  - `DifficultyWordProvider`

No jogo da forca, o Strategy foi usado para representar diferentes **estratégias de fornecimento de palavras**:

- Modo simples: escolhe uma palavra de uma lista geral.
- Modo por categoria: escolhe a palavra de uma categoria específica (frutas, animais, tecnologia).
- Modo por dificuldade: escolhe a palavra de acordo com o tamanho (fácil, médio, difícil).

Todas as estratégias implementam o mesmo método `get_word()`, permitindo que a classe `Game` utilize qualquer uma delas de forma transparente.

### 3.3. Benefícios no contexto do projeto

- Permite adicionar novas formas de escolher palavras (ex.: carregar de arquivo, banco de dados, API) sem alterar a lógica principal do jogo.
- Torna o código mais flexível e expansível.
- Evita condicionais extensos dentro de `Game` para decidir como selecionar a palavra.

---

## 4. Padrão Factory Method

### 4.1. Visão geral teórica

O padrão **Factory Method** é um padrão **criacional** cujo objetivo é **encapsular o processo de criação de objetos**. Em vez de instanciar classes concretas diretamente com `new` (ou no caso de Python, chamar a classe), a criação é delegada a um método fábrica.

Isso facilita:
- a escolha da classe concreta a ser instanciada,
- a centralização da lógica de construção,
- a desacoplagem entre o código cliente e as implementações específicas.

### 4.2. Aplicação no projeto

- **Arquivo:** `word_provider.py`
- **Classe:** `WordProviderFactory`
- **Método estático:** `create_provider(mode: str, **kwargs)`

No projeto, o Factory Method é responsável por:

- Criar o `WordProvider` adequado de acordo com a escolha do usuário:
  - `"simples"` → `SimpleRandomWordProvider`
  - `"categoria"` → `CategoryWordProvider`
  - `"dificuldade"` → `DifficultyWordProvider`

### 4.3. Benefícios no contexto do projeto

- A lógica de decisão sobre **qual Strategy utilizar** fica concentrada em um único lugar.
- O código que utiliza o provedor de palavras (`main.py` e `Game`) não precisa conhecer os detalhes das classes concretas.
- Facilita a manutenção: se no futuro uma nova implementação de `WordProvider` for criada, basta ajustá-la na fábrica.

---

## 5. Padrão Observer

### 5.1. Visão geral teórica

O padrão **Observer** pertence ao grupo de padrões **comportamentais**. Sua ideia principal é estabelecer uma relação **um-para-muitos** entre objetos, onde:

- um objeto “sujeito” (subject) mantém uma lista de “observadores” (observers),
- sempre que ocorre uma mudança de estado no sujeito, todos os observadores são notificados.

É útil para:
- registrar logs,
- atualizar interfaces,
- calcular estatísticas,
- disparar eventos sem acoplamento forte entre classes.

### 5.2. Aplicação no projeto

- **Arquivo:** `observers.py`
- **Interface:** `GameObserver`
- **Observadores concretos:**
  - `ConsoleLoggerObserver`
  - `StatsObserver`
- **Sujeito:** classe `Game` (arquivo `game.py`), que possui:
  - lista de observadores,
  - método `add_observer`,
  - método `notify(event_type, data)`.

Eventos notificados:
- `game_started`
- `guess`
- `correct_guess`
- `wrong_guess`
- `game_won`
- `game_lost`
- `state_changed`

### 5.3. Benefícios no contexto do projeto

- Permite adicionar funcionalidades como log e estatísticas **sem alterar a lógica central do jogo**.
- Facilita extensões futuras (ex.: salvar logs em arquivo, enviar dados para API, etc.).
- Reduz o acoplamento: o jogo não precisa conhecer os detalhes de como cada observador processa os eventos.

---

## 6. Padrão State

### 6.1. Visão geral teórica

O padrão **State** é um padrão **comportamental** que permite que um objeto **altere seu comportamento dependendo do seu estado interno**, como se ele mudasse de classe em tempo de execução.

Em vez de:
- usar condicionais do tipo `if estado == "jogando"` / `elif estado == "venceu"` etc.,
- cada estado é representado por uma classe distinta que implementa uma interface comum.

### 6.2. Aplicação no projeto

- **Arquivo:** `game_state.py`
- **Interface:** `GameState`
- **Estados concretos:**
  - `PlayingState`
  - `WonState`
  - `LostState`
- **Contexto:** classe `Game` (arquivo `game.py`), que mantém um atributo `state` e delega a ele o comportamento de `guess`.

No estado `PlayingState`:
- são processadas as tentativas de letras,
- são atualizadas letras corretas/incorretas,
- é verificado se o jogo foi vencido ou perdido,
- a mudança de estado é feita via `game.change_state(...)`.

Nos estados `WonState` e `LostState`:
- novas tentativas não são mais permitidas,
- é exibida uma mensagem informando que o jogo acabou.

### 6.3. Benefícios no contexto do projeto

- Remove condicionais baseadas em estado espalhadas pelo código.
- Torna o comportamento de cada estado mais claro e isolado.
- Facilita a inclusão de novos estados no futuro, se o jogo evoluir (ex.: estado de pausa).

---

## 7. Comparações, variações e combinações

### 7.1. Relação entre Strategy e Factory Method

- Strategy define o **comportamento intercambiável** (`WordProvider`).
- Factory Method centraliza a **criação** da Strategy adequada (`WordProviderFactory`).

Neste projeto, os dois padrões foram combinados:
- o Factory Method escolhe **qual Strategy** será utilizada com base nas escolhas do usuário.

### 7.2. Relação entre State e Observer

- State muda o comportamento do jogo conforme o estado atual (`PlayingState`, `WonState`, `LostState`).
- Observer reage aos eventos importantes (início, vitória, derrota, mudanças de estado).

Quando o estado é alterado para `WonState` ou `LostState`, o jogo notifica observadores, que podem registrar logs e estatísticas, mostrando uma combinação prática entre os padrões.

### 7.3. Variações possíveis

- Adicionar uma Strategy de palavras que lê de arquivo externo.
- Adicionar um Observer que salva o histórico de partidas em um arquivo CSV.
- Expandir o State com um estado de “Pausa” ou “Menu principal”.
- Converter a aplicação para interface gráfica mantendo a mesma arquitetura.

---

## 8. Conclusão

A implementação do Jogo da Forca em Python mostrou que é possível aplicar padrões de projeto de forma **simples, mas organizada**, mesmo em uma aplicação pequena.

Os padrões selecionados — **Singleton, Strategy, Factory Method, Observer e State** — trouxeram benefícios claros de:
- desacoplamento,
- flexibilidade,
- facilidade de manutenção,
- extensibilidade futura.

Além de atender aos requisitos da atividade, o projeto demonstra, na prática, como conceitos estudados teoricamente podem ser utilizados para melhorar a qualidade de código e a arquitetura de sistemas.
