import os
import base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def encrypt_data(data, key):
    """Шифрування даних за допомогою AES-GCM."""
    aes = AESGCM(key)

    nonce = os.urandom(12)
    ciphertext = aes.encrypt(nonce, data.encode("utf-8"), None)

    result = nonce + ciphertext

    return base64.b64encode(result).decode("utf-8")


def decrypt_data(encrypted_data, key):
    """Дешифрування та перевірка автентичності даних."""
    raw_data = base64.b64decode(encrypted_data)

    nonce = raw_data[:12]
    ciphertext = raw_data[12:]

    aes = AESGCM(key)

    decrypted = aes.decrypt(nonce, ciphertext, None)

    return decrypted.decode("utf-8")

