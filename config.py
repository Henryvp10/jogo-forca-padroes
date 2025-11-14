class _SingletonMeta(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            instance = super().__call__(*args, **kwargs)
            cls._instances[cls] = instance
        return cls._instances[cls]


class Config(metaclass=_SingletonMeta):
    """Singleton responsável pelas configurações globais do jogo."""

    def __init__(self):
        # número máximo de erros permitidos antes do jogador perder
        self.max_errors = 6
        # se dicas estão habilitadas (poderia ser usado em evoluções futuras)
        self.enable_tips = True
        # modo padrão de seleção de palavras
        self.default_word_mode = "simples"
