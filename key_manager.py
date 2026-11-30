import os
import secrets
from pathlib import Path

KEY_DIR = Path("keys")
KEY_FILE = KEY_DIR / "aes.key"


def generate_key():
    """Генерація 256-бітного ключа AES."""
    return secrets.token_bytes(32)


def save_key(key):
    """Збереження ключа у файл із обмеженням доступу."""
    KEY_DIR.mkdir(exist_ok=True)

    with open(KEY_FILE, "wb") as file:
        file.write(key)

    os.chmod(KEY_FILE, 0o600)


def load_key():
    """Завантаження ключа з файлового сховища."""
    if not KEY_FILE.exists():
        key = generate_key()
        save_key(key)
        return key

    return KEY_FILE.read_bytes()


def rotate_key():
    """Створення та збереження нового ключа."""
    new_key = generate_key()
    save_key(new_key)
    return new_key
