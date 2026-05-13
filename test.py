from logging import error
import tiktoken
from itertools import cycle

def main():
    FG_BRIGHT_GREEN = "\033[38:5:118m"
    FG_GREEN = "\033[38:5:34m"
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

    print(
        f"{FG_GREEN}=========================================={RESET}\n   {FG_BRIGHT_GREEN}WELCOME TO GPT TOKENIZER   {RESET}\n{FG_GREEN}=========================================={RESET}"
    )
    text = input("Enter the text: ")
    enc = tiktoken.get_encoding("o200k_base")
    tokens = enc.encode(text)
    token_bytes = enc.decode_tokens_bytes(tokens)
    for token, color in zip(token_bytes, color_cycle):
        print(f"{color}\033[38;5;232m{token.decode('utf-8', errors="replace")}{RESET}", end="")
    print("")

main()
