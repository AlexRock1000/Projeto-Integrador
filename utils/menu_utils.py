def display_menu(title, options):
    """Imprime um menu com título e lista de opções.

    Args:
        title (str): Título do menu.
        options (list[str]): Lista de textos de opção.
    """
    print("\n" + "-" * 25)
    print(f"  {title}")
    print("-" * 25)
    for i, opt in enumerate(options, start=1):
        print(f"{i} - {opt}")
    print("0 - SAIR")


def get_choice(max_choice, prompt="Escolha uma opção: "):
    """Lê e valida a escolha do usuário como inteiro entre 0 e max_choice.

    Retorna 0 se o usuário digitar 0.
    """
    while True:
        try:
            entrada = input(prompt).strip()
            if entrada == "0":
                return 0
            escolha = int(entrada)
            if 1 <= escolha <= max_choice:
                return escolha
            print("Opção inválida.")
        except ValueError:
            print("Digite um número válido.")


def run_menu_loop(options_map, title="MENU"):
    """Executa um loop de menu onde options_map é lista de tuples (nome, função).

    A função associada é chamada quando o usuário seleciona a opção.
    """
    option_names = [name for name, _ in options_map]
    while True:
        display_menu(title, option_names)
        choice = get_choice(len(option_names))
        if choice == 0:
            break
        _, func = options_map[choice - 1]
        try:
            func()
        except TypeError:
            # Caso seja uma função que receba argumentos, ignore aqui.
            func
