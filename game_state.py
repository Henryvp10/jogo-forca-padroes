from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from game import Game  # apenas para type hints, evita import circular real


class GameState(ABC):
    """State: interface para os estados do jogo da forca."""

    @abstractmethod
    def handle_guess(self, game: "Game", letter: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def name(self) -> str:
        raise NotImplementedError


class PlayingState(GameState):
    """Estado em que o jogo está em andamento."""

    def name(self) -> str:
        return "Jogando"

    def handle_guess(self, game: "Game", letter: str) -> None:
        # evita repetir letras já tentadas
        if letter in game.guessed_letters or letter in game.wrong_letters:
            print("Você já tentou essa letra. Tente outra.")
            return

        game.notify("guess", {"letter": letter})

        if letter in game.secret_word:
            game.guessed_letters.add(letter)
            game.notify("correct_guess", {"letter": letter})
            if game.is_won():
                from game_state import WonState  # import local para evitar ciclo
                game.change_state(WonState())
                game.notify("game_won", {"word": game.secret_word})
        else:
            game.wrong_letters.add(letter)
            game.notify(
                "wrong_guess",
                {"letter": letter, "errors": len(game.wrong_letters)},
            )
            if game.is_lost():
                from game_state import LostState
                game.change_state(LostState())
                game.notify("game_lost", {"word": game.secret_word})


class WonState(GameState):
    """Estado em que o jogador venceu o jogo."""

    def name(self) -> str:
        return "Venceu"

    def handle_guess(self, game: "Game", letter: str) -> None:
        print("O jogo já terminou. Você venceu! Inicie um novo jogo para continuar.")


class LostState(GameState):
    """Estado em que o jogador perdeu o jogo."""

    def name(self) -> str:
        return "Perdeu"

    def handle_guess(self, game: "Game", letter: str) -> None:
        print("O jogo já terminou. Você perdeu. Inicie um novo jogo para continuar.")
