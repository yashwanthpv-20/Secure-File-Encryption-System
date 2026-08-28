from cryptography.fernet import Fernet
import os

KEY_FILE = "encryption_key.key"

# Generate and store encryption key
def generate_key():
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as key_file:
            key_file.write(key)

def load_key():
    with open(KEY_FILE, "rb") as key_file:
        return key_file.read()

generate_key()
fernet = Fernet(load_key())

def encrypt_file(file_path):
    """Encrypts any file type."""
    if not os.path.exists(file_path):
        return None

    encrypted_file_path = file_path + ".enc"

    with open(file_path, "rb") as file:
        file_data = file.read()

    encrypted_data = fernet.encrypt(file_data)

    with open(encrypted_file_path, "wb") as file:
        file.write(encrypted_data)

    return encrypted_file_path

def decrypt_file(encrypted_file, output_folder):
    """Decrypts an encrypted file and saves it in the selected folder."""
    if not os.path.exists(encrypted_file):
        return None

    decrypted_file_path = os.path.join(output_folder, os.path.basename(encrypted_file).replace(".enc", ""))

    with open(encrypted_file, "rb") as file:
        encrypted_data = file.read()

    decrypted_data = fernet.decrypt(encrypted_data)

    with open(decrypted_file_path, "wb") as file:
        file.write(decrypted_data)

    return decrypted_file_path