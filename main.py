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
    parse_mode = input_str("You want to create password or passphrase? Please input 1 or 2, 1 stands for password 2 for passphrase!")
    validated_parse_mode = validate_parse_mode(parse_mode)
    if validated_parse_mode == "password":
        key = load_key("key")

        if not key:
            key = crypto.Cipher.generate_key()
            save_key("key", key)

        cryptog = crypto.Cipher(key)

        config = {"howlong" : input_str("How long you wanna your password be?(Default is 12)"),
                "howmuch" : input_str("How many passwords you want?(Default is 1)"),
                "isup" : input_str("Do you want upper letters?(Y/N)"),
                "isdown" : input_str("Do you want lower letters?(Y/N)"),
                "isnumber" : input_str("Do you want numbers?(Y/N)"),
                "ispunct" : input_str("Do you want punctuations?(Y/N)"),
                "banletters" : input_str("Do you want banletters?(Y/N)"),
                "save_in_copyboard" : input_str("Do you want save in copyboard?(Y/N)")}


        first_valid_data = validating(config)
        final_valid_data = validate_length_vs_requirements(first_valid_data)

        alphabet = creating_alphabet(final_valid_data)
        password = generate_passwords(final_valid_data, alphabet)
        encrypt_password = cryptog.encrypt(password)
        encrypt_password_string = []

        for i in range(len(encrypt_password)):
            encrypt_password_string.append(encrypt_password[i].decode("utf-8"))

        #save(encrypt_password_string)
        #decrypt_password = cryptog.decrypt(load_all())
        delete(4)
        print(len(load_all()))

        warning_message("Warning: Saved to copyboard will be only last password!")
        output(password, final_valid_data)

    if validated_parse_mode == "passphrase":
        words = load_words()
        warning_message("Optimal amount of words in your passphrase starting from 6.")
        how_long = input_str("How many words you want to be in your passphrase?(Default is 1)")
        separator = ask_separator()
        validated_how_long = validate_how_long(how_long)
        how_much = input_str("How many passphrases you want?(Default is 1)")
        validated_how_much = valdidate_how_much(how_much)

        passphrases = create_passphrase(words, validated_how_long, validated_how_much, separator)
        for passphrase in passphrases:
            output_passphrases(passphrase, crypto.passphrase_entropy(int(how_long)))