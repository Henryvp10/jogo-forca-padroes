from abc import ABC, abstractmethod


class GameObserver(ABC):
    """Observer: interface para observadores do jogo."""

    @abstractmethod
    def update(self, event_type: str, data: dict) -> None:
        raise NotImplementedError


class ConsoleLoggerObserver(GameObserver):
    """Observer concreto: registra eventos no console."""

    def update(self, event_type: str, data: dict) -> None:
        if event_type == "game_started":
            print("[LOG] Novo jogo iniciado. Palavra com", data.get("word_length"), "letras.")
        elif event_type == "guess":
            print(f"[LOG] Jogador tentou a letra: {data.get('letter')}")
        elif event_type == "correct_guess":
            print(f"[LOG] Letra correta: {data.get('letter')}")
        elif event_type == "wrong_guess":
            print(f"[LOG] Letra errada: {data.get('letter')} | Erros: {data.get('errors')}")
        elif event_type == "game_won":
            print("[LOG] Jogador venceu! Palavra:", data.get("word"))
        elif event_type == "game_lost":
            print("[LOG] Jogador perdeu. Palavra era:", data.get("word"))
        elif event_type == "state_changed":
            print("[LOG] Estado do jogo alterado para:", data.get("state"))


class StatsObserver(GameObserver):
    """Observer concreto: acumula estatísticas simples de vitórias/derrotas."""

    def __init__(self) -> None:
        self.total_games = 0
        self.victories = 0
        self.defeats = 0

    def update(self, event_type: str, data: dict) -> None:
        if event_type == "game_started":
            self.total_games += 1
        elif event_type == "game_won":
            self.victories += 1
            self._print_stats()
        elif event_type == "game_lost":
            self.defeats += 1
            self._print_stats()

    def _print_stats(self) -> None:
        print(f"[STATS] Jogos: {self.total_games} | Vitórias: {self.victories} | Derrotas: {self.defeats}")
