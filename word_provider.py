from abc import ABC, abstractmethod
import random


class WordProvider(ABC):
    """Strategy: define a interface para provedores de palavras."""

    @abstractmethod
    def get_word(self) -> str:
        """Retorna uma palavra secreta para o jogo."""
        raise NotImplementedError


class SimpleRandomWordProvider(WordProvider):
    """Strategy concreta: escolhe uma palavra aleatória de uma lista fixa."""

    def __init__(self):
        self._words = [
            "python", "banana", "computador", "internet",
            "telefone", "janela", "cachorro", "gato",
        ]

    def get_word(self) -> str:
        return random.choice(self._words)


class CategoryWordProvider(WordProvider):
    """Strategy concreta: escolhe uma palavra com base em categorias."""

    def __init__(self, category: str = "frutas"):
        self._categories = {
            "frutas": ["banana", "maca", "uva", "laranja", "abacaxi"],
            "animais": ["cachorro", "gato", "elefante", "leao", "tigre"],
            "tecnologia": ["python", "computador", "teclado", "monitor"],
        }
        self._category = category if category in self._categories else "frutas"

    def get_word(self) -> str:
        return random.choice(self._categories[self._category])


class DifficultyWordProvider(WordProvider):
    """Strategy concreta: escolhe palavra por dificuldade (tamanho)."""

    def __init__(self, level: str = "facil"):
        self._levels = {
            "facil": [w for w in ["sol", "mar", "lua", "uva", "flor"] if len(w) <= 4],
            "medio": [w for w in ["banana", "janela", "cachorro", "gato"] if 5 <= len(w) <= 7],
            "dificil": [w for w in ["computador", "elefante", "internet"] if len(w) >= 8],
        }
        self._level = level if level in self._levels else "facil"

    def get_word(self) -> str:
        return random.choice(self._levels[self._level])


class WordProviderFactory:
    """Factory Method: cria instâncias de provedores de palavras."""

    @staticmethod
    def create_provider(mode: str, **kwargs) -> WordProvider:
        mode = mode.lower()
        if mode == "simples":
            return SimpleRandomWordProvider()
        if mode == "categoria":
            category = kwargs.get("category", "frutas")
            return CategoryWordProvider(category=category)
        if mode == "dificuldade":
            level = kwargs.get("level", "facil")
            return DifficultyWordProvider(level=level)

        # modo padrão
        return SimpleRandomWordProvider()
