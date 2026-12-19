YES_INPUTS = ("yes", "y", "true", "t", "1")
NO_INPUTS = ("no", "n", "false", "f", "0")
PASSWORD_INPUTS = ("password", "pass", "pw", "pwd", "p", "1", "random", "chars", "characters")
PASSPHRASE_INPUTS = ("passphrase", "phrase", "pp", "words", "word", "w", "2", "diceware", "sentence")

def validate_integer(integer: str, default: int | None = None, min_value: int = 1) -> int | str:
        if integer == "" and default is not None:
            return default

        if integer.isdigit():
            number = int(integer)
            if number >= min_value:
                return number
            return f"Please enter a number not less than {min_value}!"
        else:
            return "Please enter a valid number!"


def validate_boolean(choice: str, default: bool | None = None) -> bool | None:
    if choice.strip().lower() in YES_INPUTS:
        return True

    if choice.strip().lower() in NO_INPUTS:
        return False

    if choice == "" and default is not None:
        return default

    return None

def validate_length_vs_requirements(config: dict) -> dict:
    required_count: int = sum([config["isup"], config["isdown"], config["isnumber"], config["ispunct"]])
    if config["howlong"] < required_count:
        print(f"Попередження: довжина пароля збільшена з {config['howlong']} "
              f"до {required_count}, оскільки обрано {required_count} типів символів.")
        config["howlong"] = required_count

    return config


def validate_parse_mode(choice: str) -> str | None:
    if choice.strip().lower() in PASSWORD_INPUTS:
        return "password"

    if choice.strip().lower() in PASSPHRASE_INPUTS:
        return "passphrase"

    return None