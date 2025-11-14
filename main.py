from config import Config
from game import Game
from word_provider import WordProviderFactory
from observers import ConsoleLoggerObserver, StatsObserver
from game_state import PlayingState


def choose_word_provider(config: Config):
    print("=== Configuração do jogo da forca ===")
    print("1 - Modo simples (palavra aleatória)")
    print("2 - Modo por categoria")
    print("3 - Modo por dificuldade")

    option = input("Escolha uma opção (1/2/3): ").strip()

    if option == "2":
        print("Categorias disponíveis: frutas, animais, tecnologia")
        category = input("Digite a categoria desejada: ").strip().lower()
        return WordProviderFactory.create_provider("categoria", category=category)
    elif option == "3":
        print("Níveis disponíveis: facil, medio, dificil")
        level = input("Digite o nível desejado: ").strip().lower()
        return WordProviderFactory.create_provider("dificuldade", level=level)
    else:
        return WordProviderFactory.create_provider("simples")


def game_loop():
    config = Config()
    word_provider = choose_word_provider(config)
    game = Game(word_provider)

    # registrando observadores (Observer)
    logger = ConsoleLoggerObserver()
    stats = StatsObserver()
    game.add_observer(logger)
    game.add_observer(stats)

    while True:
        game.start()

        while isinstance(game.state, PlayingState):
            print("\nPalavra:", game.get_masked_word())
            print("Letras erradas:", ", ".join(sorted(game.wrong_letters)) or "nenhuma")
            print("Tentativas restantes:", game.errors_remaining())

            letter = input("Digite uma letra (ou 'sair' para encerrar): ").strip().upper()
            if letter.lower() == "sair":
                print("Encerrando o jogo...")
                return

            if len(letter) != 1 or not letter.isalpha():
                print("Por favor, digite apenas uma letra.")
                continue

            game.guess(letter)

        print("\n=== Fim da partida ===")
        print("A palavra era:", game.secret_word)
        play_again = input("Deseja jogar novamente? (s/n): ").strip().lower()
        if play_again != "s":
            print("Obrigado por jogar!")
            break


if __name__ == "__main__":
    game_loop()
