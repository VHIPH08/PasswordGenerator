from generator import generate_passwords, creating_alphabet, create_passphrase
from ui import *
from validate import *
import crypto
from Storage import *

#треба переробити валідацію і інпут

if __name__ == "__main__":
    #asking for choice what to create password or passphrase
    #input of validation is password, passphrase, error
    #error - stand for incorrect input
    parse_mode = input_parse_mode("You want to create password or passphrase? Please input 1 or 2, 1 stands for password 2 for passphrase!")
    if parse_mode == "password":
        key = load_key("key")

        if not key:
            key = crypto.Cipher.generate_key()
            save_key("key", key)

        cryptog = crypto.Cipher(key)

        config = {"howlong" : input_integer("How long you wanna your password be?(Default is 12)", default=12),
                "howmuch" : input_integer("How many passwords you want?(Default is 1)", default=1),
                "isup" : input_yes_or_no("Do you want upper letters?(Y/N)"),
                "isdown" : input_yes_or_no("Do you want lower letters?(Y/N)"),
                "isnumber" : input_yes_or_no("Do you want numbers?(Y/N)"),
                "ispunct" : input_yes_or_no("Do you want punctuations?(Y/N)"),
                "banletters" : input_yes_or_no("Do you want banletters?(Y/N)"),
                "save_in_copyboard" : input_yes_or_no("Do you want save in copyboard?(Y/N)")}


        validated_config = validate_length_vs_requirements(config)

        alphabet = creating_alphabet(validated_config)
        passwords = generate_passwords(validated_config, alphabet)
        encrypt_password = cryptog.encrypt(passwords)
        encrypt_password_string = []

        for i in range(len(encrypt_password)):
            encrypt_password_string.append(encrypt_password[i].decode("utf-8"))

        warning_message("Warning: Saved to copyboard will be only last password!")
        output(passwords, validated_config)

    if parse_mode == "passphrase":
        words = load_words()
        warning_message("Optimal amount of words in your passphrase starting from 6.")
        how_long = input_integer("How many words you want to be in your passphrase?(Default is 1)", default=1)
        how_much = input_integer("How many passphrases you want?(Default is 1)", default=1)
        separator = ask_separator()


        passphrases = create_passphrase(words, how_long, how_much, separator)
        for passphrase in passphrases:
            output_passphrases(passphrase, crypto.passphrase_entropy(int(how_long)))

    #part where the save into txt will go
    save_choice = input_yes_or_no("Do you want to save your password(s) or passphrases into txt file?(Y/N)")
    if save_choice:
        if passphrases:
            save([passphrase.encode("utf-8") for passphrase in passphrases])
        else:
            save([password.encode("utf-8") for password in passwords])
