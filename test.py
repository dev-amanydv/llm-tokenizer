import tiktoken
from itertools import cycle


def encode(text, model):
    enc = tiktoken.encoding_for_model(model)
    tokens = enc.encode(text)
    token_bytes = enc.decode_tokens_bytes(tokens)
    return token_bytes


def update_model(models):
    RESET = "\033[0m"
    print(f"   \033[38;5;233mSelect Model(↑/↓){RESET}")
    for i in models:
        print(f"    \033[38:5:141m{i}")
    option = input(f"\033[38;5;240m    > {RESET}")
    match option.strip():
        case 1 | "1" | "1." | "gpt2":
            model_name = models[0]
            model = model_name[3:]
            print(f"   \033[38;5;240mModel is set to \033[38;5;117m{model}{RESET}")
        case 2 | "2" | "2." | "gpt-3.5-turbo":
            model_name = models[1]
            model = model_name[3:]
            print(f"   \033[38;5;240mModel is set to \033[38;5;117m{model}{RESET}")
        case 3 | "3" | "3." | "gpt-4":
            model_name = models[2]
            model = model_name[3:]
            print(f"   \033[38;5;240mModel is set to \033[38;5;117m{model}{RESET}")
        case 4 | "4" | "4." | "gpt-4o":
            model_name = models[3]
            model = model_name[3:]
            print(f"   \033[38;5;240mModel is set to \033[38;5;117m{model}{RESET}")
        case _:
            print(f"   \033[38;5;240mInvalid model selection{RESET}")
            return None
    return model


def render_token_bytes(token_bytes):
    RESET = "\033[0m"
    colors = [
        "\033[48;5;117m",
        "\033[48;5;216m",
        "\033[48;5;183m",
        "\033[48;5;156m",
        "\033[48;5;210m",
        "\033[48;5;222m",
        "\033[48;5;153m",
        "\033[48;5;181m",
    ]
    color_cycle = cycle(colors)
    print("")
    for token, color in zip(token_bytes, color_cycle):
        print(
            f"{color}\033[38;5;232m{token.decode('utf-8', errors='replace')}{RESET}",
            end="",
        )
    print(f"\n\033[38;5;240m--------------------------{RESET}")


def render_banner(model):
    FG_BRIGHT_GREEN = "\033[38:5:118m"
    FG_GREEN = "\033[38:5:34m"
    RESET = "\033[0m"

    print(
        f"{FG_GREEN}========================================================={RESET}\n              {FG_BRIGHT_GREEN}WELCOME TO GPT-TOKENIZER   {RESET}\n{FG_GREEN}========================================================={RESET}\n"
    )

    print(
        f"\033[38;5;240m(Use /model to change the model, the default is\033[38;5;105m {model}{RESET}\033[38;5;240m){RESET}\n"
    )


def handle_clear(model):
    print("\033[2J\033[H", end="\n\n")
    render_banner(model)


def main():

    models = [
        "1. gpt2",
        "2. gpt-3.5-turbo",
        "3. gpt-4",
        "4. gpt-4o",
    ]
    model_name = models[3]
    model = model_name[3:]
    RESET = "\033[0m"
    render_banner(model)


    while True:
        text = input("> ")
        if text.startswith("/"):
            match text:
                case "/model":
                    new_model = update_model(models)
                    if new_model:
                        model = new_model
                    continue
                case "/clear":
                    handle_clear(model)
                    continue
                case "/bye":
                    break
                case _:
                    print(f"   \033[38;5;240mInvalid command.{RESET}")
                    print(f"   \033[38;5;240m/clear -> to clear history.{RESET}")
                    print(f"   \033[38;5;240m/model -> to change encoding.{RESET}")
                    print(f"   \033[38;5;240m/bye -> to exit.{RESET}")
        else:
            token_bytes = encode(text, model)
            render_token_bytes(token_bytes)


main()
