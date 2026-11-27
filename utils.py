import os
import base64
import cryptography
from cryptography.fernet import Fernet


class ColoredText:
    __colors = {
        "red": (255, 0, 0),
        "green": (0, 255, 0),
        "blue": (0, 0, 255),
        "yellow": (255, 255, 0),
        "dodgerblue": (30, 144, 255),
        "gray": (128, 128, 128)
    }

    def __init__(self):
        # On Windows traditional cmd, colored text output is by defualt off so turning it on by using os.system("")
        import sys
        if sys.platform == "win32":
            os.system("")

    def add_color(self, color_name, rgb):
        if type(color_name) == str and type(rgb) == tuple and rgb[0] <= 255 and rgb[1] <=255 and rgb[2] <= 255:
            self.__colors[color_name] = rgb

    def colored_text(self, text, color):
        if type(color) == str:
            r, g, b = self.__colors.get(color, (255, 255, 255))
        else:
            r, g, b = color
        return f"\033[38;2;{r};{g};{b}m{text}\033[38;2;255;255;255m"


colored_text = ColoredText()
colored_text = colored_text.colored_text


def create_key(password, code="ec"):
    # Make password length 32 characters
    padding = 32 - len(password)
    padding = (padding // len(code)) + (padding % len(code))
    password += code * padding
    password = password[0:32]
    # and convert it to Base64 as Fernet takes 32 bytes Base64 encoded key
    key = base64.urlsafe_b64encode(password.encode())
    return key


def process_password():
    # Password will be used as a key to encrypt/decrypt
    password = input("Enter Password (8-32 Characters): ")
    print()
    password_len = len(password)
    if password_len < 8:
        print(colored_text("Password Must Be At least 8 Characters\n", "red"))
        # Prompt user for password again
        return process_password()
    elif password_len > 32:
        print(colored_text("Password Maximum Length Is 32 Characters\n", "red"))
        return process_password()
    else:
        return create_key(password)


def encrypt_file(file, key):
    # Creating a fernet object with the key
    fernet = Fernet(key)
    # Encrypting file data
    encrypted_file_data = fernet.encrypt(file.read())
    return encrypted_file_data


def decrypt_file(file, key):
    # Creating a fernet object with the key
    fernet = Fernet(key)
    try:
        # Decrypting file data
        decrypted_file_data = fernet.decrypt(file.read())
        return decrypted_file_data
    except cryptography.fernet.InvalidToken:
        return False


def encrypt_decrypt_file(file_location, key, decrypt=False):
    # opening file in reading-writing and binary mode (rb+)
    try:
        with open(file_location, "rb+") as file:
            if decrypt:
                file_data = decrypt_file(file, key)
                if file_data is False:
                    print(colored_text("Incorrect Password: Decryption Failed\n", "red"))
                    key = process_password()
                    return encrypt_decrypt_file(file_location, key, decrypt)
            else:
                # Encrypting file
                file_data = encrypt_file(file, key)
            # Putting cursor at beginning of the file and truncating (deleting original file data)
            # so that new encrypted/decrypted data can be written to the file
            file.seek(0)
            file.truncate()
            # Writing encrypted/decrypted data to the file
            file.write(file_data)
    except Exception as e:
        print(colored_text("Error Occurred:", "red"), e)


def encrypt_decrypt_folders(location, key, decrypt=False):
    # Get a list of all files and folders that is in this folder (location)
    dirlist = os.listdir(location)
    folders = []
    for item in dirlist:
        item = os.path.join(location, item)
        if os.path.isdir(item):
            folders.append(item)
        else:
            encrypt_decrypt_file(item, key, decrypt)
    # Encrypting/decrypting folders that is in this folder
    for folder in folders:
        encrypt_decrypt_folders(folder, key, decrypt)
