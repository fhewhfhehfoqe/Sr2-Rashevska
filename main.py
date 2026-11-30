import tkinter as tk
from tkinter import messagebox

from crypto_module import encrypt_data, decrypt_data
from key_manager import load_key, generate_key, save_key, rotate_key


class AESApplication:
    def __init__(self, root):
        self.root = root
        self.root.title("AES-256-GCM Encryption")
        self.root.geometry("700x600")

        self.key = load_key()

        self.create_interface()

    def create_interface(self):
        tk.Label(
            self.root,
            text="AES-256-GCM Encryption System",
            font=("Arial", 16, "bold")
        ).pack(pady=10)

        tk.Label(
            self.root,
            text="Введіть текст для шифрування:"
        ).pack()

        self.input_text = tk.Text(
            self.root,
            height=6,
            width=70
        )
        self.input_text.pack(pady=5)

        tk.Button(
            self.root,
            text="Зашифрувати",
            command=self.encrypt
        ).pack(pady=5)

        tk.Label(
            self.root,
            text="Зашифровані дані:"
        ).pack()

        self.encrypted_text = tk.Text(
            self.root,
            height=6,
            width=70
        )
        self.encrypted_text.pack(pady=5)

        tk.Button(
            self.root,
            text="Дешифрувати",
            command=self.decrypt
        ).pack(pady=5)

        tk.Label(
            self.root,
            text="Результат дешифрування:"
        ).pack()

        self.decrypted_text = tk.Text(
            self.root,
            height=6,
            width=70
        )
        self.decrypted_text.pack(pady=5)

        tk.Button(
            self.root,
            text="Згенерувати новий ключ",
            command=self.generate
        ).pack(pady=5)

        tk.Button(
            self.root,
            text="Ротація ключа",
            command=self.rotate
        ).pack(pady=5)

        self.status = tk.Label(
            self.root,
            text="Статус: система готова",
            fg="green"
        )
        self.status.pack(pady=10)

    def encrypt(self):
        text = self.input_text.get("1.0", tk.END).strip()

        if not text:
            messagebox.showwarning(
                "Помилка",
                "Введіть текст для шифрування."
            )
            return

        try:
            encrypted = encrypt_data(text, self.key)

            self.encrypted_text.delete("1.0", tk.END)
            self.encrypted_text.insert(tk.END, encrypted)

            self.status.config(
                text="Статус: шифрування успішне",
                fg="green"
            )

        except Exception as error:
            messagebox.showerror("Помилка", str(error))

    def decrypt(self):
        encrypted = self.encrypted_text.get(
            "1.0", tk.END
        ).strip()

        if not encrypted:
            messagebox.showwarning(
                "Помилка",
                "Немає даних для дешифрування."
            )
            return

        try:
            decrypted = decrypt_data(encrypted, self.key)

            self.decrypted_text.delete("1.0", tk.END)
            self.decrypted_text.insert(tk.END, decrypted)

            self.status.config(
                text="Статус: дешифрування успішне",
                fg="green"
            )

        except Exception:
            self.decrypted_text.delete("1.0", tk.END)

            self.status.config(
                text="Статус: перевірка автентичності не пройдена",
                fg="red"
            )

            messagebox.showerror(
                "Помилка",
                "Дані пошкоджені або використано неправильний ключ."
            )

    def generate(self):
        self.key = generate_key()
        save_key(self.key)

        self.status.config(
            text="Статус: новий ключ створено",
            fg="green"
        )

        messagebox.showinfo(
            "Ключ",
            "Новий ключ AES-256 створено та збережено."
        )

    def rotate(self):
        self.key = rotate_key()

        self.status.config(
            text="Статус: ключ ротовано",
            fg="green"
        )

        messagebox.showinfo(
            "Ротація",
            "Ключ успішно замінено."
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = AESApplication(root)
    root.mainloop()
