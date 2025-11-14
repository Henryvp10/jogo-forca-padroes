# Jogo da Forca em Python com Padrões de Projeto

Este repositório contém a implementação de um **Jogo da Forca** em Python, desenvolvido como atividade da disciplina de **Padrões e Arquitetura de Software**.

O foco do projeto é **aplicar e justificar o uso de padrões de projeto**, utilizando como referência o conteúdo da plataforma Refactoring.Guru.

---

## 🎯 Objetivo

- Implementar uma aplicação simples (jogo em console) em Python.
- Aplicar **pelo menos 4 padrões de projeto**.
- Documentar o estudo teórico e as justificativas do uso de cada padrão.

---

## 🧩 Padrões de projeto implementados

### 1. Singleton (Criacional)

- **Onde:** `config.py` (classe `Config`)
- **Função:** centralizar configurações globais do jogo (ex.: número máximo de erros) em uma única instância acessível em toda a aplicação.

### 2. Strategy (Comportamental)

- **Onde:** `word_provider.py` (interface `WordProvider` e classes concretas `SimpleRandomWordProvider`, `CategoryWordProvider`, `DifficultyWordProvider`)
- **Função:** encapsular diferentes estratégias de fornecimento de palavras (modo simples, por categoria, por dificuldade) sem alterar o restante do código do jogo.

### 3. Factory Method (Criacional)

- **Onde:** `word_provider.py` (classe `WordProviderFactory`)
- **Função:** criar o provedor de palavras adequado com base na escolha do usuário (simples, categoria, dificuldade), centralizando a lógica de instanciação.

### 4. Observer (Comportamental)

- **Onde:** `observers.py` (interface `GameObserver` e classes `ConsoleLoggerObserver`, `StatsObserver`)
- **Função:** permitir que objetos "observem" o jogo e sejam notificados sobre eventos como início, tentativas, vitória e derrota (log e estatísticas).

### 5. State (Comportamental)

- **Onde:** `game_state.py` (interface `GameState` e estados `PlayingState`, `WonState`, `LostState`)
- **Função:** representar os diferentes estados do jogo da forca e alterar o comportamento de acordo com cada estado (jogando, venceu, perdeu).

---

## 🏗 Estrutura do projeto

```text
.
├── config.py           # Singleton de configuração
├── game.py             # Classe principal do jogo
├── game_state.py       # Implementação do padrão State
├── observers.py        # Implementação do padrão Observer
├── word_provider.py    # Strategy + Factory Method para provedores de palavras
├── main.py             # Ponto de entrada da aplicação
├── README.md           # Este arquivo
└── RESUMO.md           # Estudo teórico e justificativas dos padrões
