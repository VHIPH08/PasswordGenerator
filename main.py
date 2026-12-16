from generator import generate_passwords, creating_alphabet
from ui import *
from validate import Validator
import crypto
from Storage import *

if __name__ == "__main__":
    valid = Validator()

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


    first_valid_data = valid.validating(config)
    final_valid_data = valid.validate_length_vs_requirements(first_valid_data)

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

    console.warning_message("Warning: Saved to copyboard will be only last password!")
    console.output(password, final_valid_data)
