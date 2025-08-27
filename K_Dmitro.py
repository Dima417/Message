from customtkinter import *
from tkinter import filedialog
from PIL import Image
import os

set_appearance_mode("Dark")
set_default_color_theme("blue")  # Можно заменить на "green", "dark-blue", "purple"

class MainWindow(CTk):
    def __init__(self):
        super().__init__()

        self.geometry('600x500')
        self.title("🟦 Новий Чат")

        self.username = "Користувач"

        # Верхнее меню
        top_frame = CTkFrame(self, height=50)
        top_frame.pack(fill='x')

        CTkLabel(top_frame, text="Чат", font=CTkFont(size=18, weight="bold")).pack(side='left', padx=10)
        CTkButton(top_frame, text="Змінити імʼя", command=self.change_username).pack(side='right', padx=10)

        # Чат-область
        self.chat_frame = CTkScrollableFrame(self, fg_color="#1a1a1a")
        self.chat_frame.pack(fill='both', expand=True, padx=10, pady=(5, 0))

        # Ввід повідомлення
        bottom_frame = CTkFrame(self, height=60)
        bottom_frame.pack(fill='x', pady=(5, 10))

        self.message_entry = CTkEntry(bottom_frame, placeholder_text="Ваше повідомлення...")
        self.message_entry.pack(side='left', fill='x', expand=True, padx=(10, 5), pady=10)

        CTkButton(bottom_frame, text="📎", width=40, command=self.send_image).pack(side='left', padx=5)
        CTkButton(bottom_frame, text="Відправити", command=self.send_message).pack(side='left', padx=(5, 10))

    def change_username(self):
        new_name = CTkInputDialog(text="Введіть нове імʼя:", title="Зміна імені").get_input()
        if new_name:
            self.username = new_name

    def send_message(self):
        msg = self.message_entry.get()
        if msg:
            self.add_message(f"{self.username}: {msg}")
            self.message_entry.delete(0, END)

    def send_image(self):
        path = filedialog.askopenfilename()
        if not path:
            return
        try:
            img = CTkImage(Image.open(path), size=(200, 200))
            self.add_message(f"{self.username} надіслав(ла) зображення:", img)
        except Exception as e:
            self.add_message(f"❌ Не вдалося завантажити зображення: {e}")

    def add_message(self, text, img=None):
        bubble = CTkFrame(self.chat_frame, fg_color="#2b2b2b", corner_radius=10)
        bubble.pack(anchor="w", pady=5, padx=10, fill='x')

        if img:
            CTkLabel(bubble, text=text, image=img, compound='top').pack(anchor="w", padx=10, pady=5)
        else:
            CTkLabel(bubble, text=text, wraplength=500, anchor="w", justify="left").pack(anchor="w", padx=10, pady=5)

if __name__ == "__main__":
    app = MainWindow()
    app.mainloop()
