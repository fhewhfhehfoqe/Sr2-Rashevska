import unittest

from crypto_module import encrypt_data, decrypt_data
from key_manager import generate_key


class TestAES(unittest.TestCase):

    def setUp(self):
        self.key = generate_key()
        self.text = "Test message for AES-GCM"

    def test_encryption_decryption(self):
        encrypted = encrypt_data(self.text, self.key)
        decrypted = decrypt_data(encrypted, self.key)

        self.assertEqual(self.text, decrypted)

    def test_different_ciphertexts(self):
        encrypted1 = encrypt_data(self.text, self.key)
        encrypted2 = encrypt_data(self.text, self.key)

        self.assertNotEqual(encrypted1, encrypted2)

    def test_wrong_key(self):
        encrypted = encrypt_data(self.text, self.key)
        wrong_key = generate_key()

        with self.assertRaises(Exception):
            decrypt_data(encrypted, wrong_key)

    def test_modified_ciphertext(self):
        encrypted = encrypt_data(self.text, self.key)

        import base64

        raw = bytearray(base64.b64decode(encrypted))
        raw[-1] ^= 1

        modified = base64.b64encode(raw).decode()

        with self.assertRaises(Exception):
            decrypt_data(modified, self.key)


if __name__ == "__main__":
    unittest.main()
