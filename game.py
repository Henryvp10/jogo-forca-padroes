from typing import List, Set, Optional
from config import Config
from game_state import GameState, PlayingState
from observers import GameObserver


class Game:
    """Classe principal que representa o jogo da forca."""

    def __init__(self, word_provider) -> None:
        self.word_provider = word_provider
        self.config = Config()
        self.observers: List[GameObserver] = []

        self.secret_word: str = ""
        self.guessed_letters: Set[str] = set()
        self.wrong_letters: Set[str] = set()
        self.state: Optional[GameState] = None

    def add_observer(self, observer: GameObserver) -> None:
        self.observers.append(observer)

    def notify(self, event_type: str, data: dict) -> None:
        for observer in self.observers:
            observer.update(event_type, data)

    def start(self) -> None:
        self.secret_word = self.word_provider.get_word().upper()
        self.guessed_letters.clear()
        self.wrong_letters.clear()
        self.state = PlayingState()
        self.notify("game_started", {"word_length": len(self.secret_word)})

    def change_state(self, new_state: GameState) -> None:
        self.state = new_state
        self.notify("state_changed", {"state": new_state.name()})

    def guess(self, letter: str) -> None:
        if not self.state:
            print("O jogo ainda não foi iniciado.")
            return
        self.state.handle_guess(self, letter.upper())

    def get_masked_word(self) -> str:
        return " ".join(
            [letter if letter in self.guessed_letters else "_" for letter in self.secret_word]
        )

    def errors_remaining(self) -> int:
        return self.config.max_errors - len(self.wrong_letters)

    def is_won(self) -> bool:
        return all(letter in self.guessed_letters for letter in set(self.secret_word))

    def is_lost(self) -> bool:
        return len(self.wrong_letters) >= self.config.max_errors
