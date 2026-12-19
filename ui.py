import pyperclip
import pathlib
from time import sleep
from validate import *

SEPARATORS = {
    "1": "-",
    "2": "_",
    "3": ".",
    "4": " ",
    "5": "",  # no separator
}

MAX_SEPARATOR_LEN = 3

def input_yes_or_no(text: str, default: bool = True) -> bool:
    while True:
        boolean_input = input(text).strip().lower()
        validated_boolean = validate_boolean(boolean_input, default)
        if isinstance(validated_boolean, bool):
            return validated_boolean

        if not validated_boolean:
            return default

def input_integer(text: str, default: int = 0, min_value: int = 1) -> int:
    while True:
        integer = input(text + " ").strip().lower()
        validated_integer = validate_integer(integer, default, min_value)
        if isinstance(validated_integer, str):
            print(validated_integer)
            continue

        return validated_integer

def input_parse_mode(text: str, default: str = "password") -> str:
    while True:
        choice = input(text + " ").strip().lower()
        validated_parse_mode = validate_parse_mode(choice)
        if not validated_parse_mode:
            return default

        return validated_parse_mode

def output(passwords: list[str], config: dict) -> None:
    if config["save_in_copyboard"]:
        pyperclip.copy(passwords[-1])

    print(f"Your password(s): {passwords}")
    print("Your clipboard will be cleared after 60 seconds.")
    sleep(60)
    pyperclip.copy("")
def warning_message(string: str) -> None:
    print(string)

def load_key(name_of_file: str) -> bytes:
    try:
        path_to_file = pathlib.Path(name_of_file)
        return path_to_file.read_bytes()
    except FileNotFoundError:
        print(f"File not found: {name_of_file}")

def save_key(name_of_file:str, key:bytes) -> None:
    path_to_file = pathlib.Path(name_of_file)
    path_to_file.write_bytes(key)

def load_words() -> list[str]:
    with open("data/eff_large_wordlist.txt") as f:
        return [line.split()[-1] for line in f if line.strip()]

def output_passphrases(passphrase: str, entropy: float) -> None:
    print("Your passphrase(s): ", passphrase + " " + "Entropy of it:" + str(entropy))

def ask_separator() -> str:
    print("Choose a separator:")
    print("  1) -   2) _   3) .   4) space   5) none   6) custom")
    while True:
        choice = input("Your choice: ").strip()
        if choice in SEPARATORS:
            return SEPARATORS[choice]
        if choice == "6":
            return ask_custom_separator()
        print("Please enter a number from 1 to 6.")

def ask_custom_separator() -> str:
    while True:
        # don't strip(): the user may want a space
        sep = input(f"Enter a separator (up to {MAX_SEPARATOR_LEN} characters): ")
        if len(sep) <= MAX_SEPARATOR_LEN and sep.isprintable():
            return sep
        print("Too long or contains invalid characters.")