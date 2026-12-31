
import tkinter as tk
import random


# =========================
# ANVILBOT CHATBOT
# =========================

responses = {
    "hi": ["Hello!", "Hey!", "Hi there!"],
    "hello": ["Hey there!", "Hello!"],
    "hey": ["What's up?", "Hey!"],
    "bye": ["Goodbye!", "See you later!"],
    "thanks": ["You're welcome!", "No problem!"],
    "how are you": ["I'm doing great!", "Pretty good!"],
    "python": ["Python is awesome!"],
    "who are you": ["I'm AnvilBot!"],
    "help": ["How can I help you?"]
}


def rep():
    print("AnvilBot Chatbot Started!")

    while True:
        user = input("You: ").lower().strip()

        if user in ["exit", "quit"]:
            print("AnvilBot: Goodbye!")
            break

        print("AnvilBot:", random.choice(
            responses.get(user, ["I don't understand that yet!"])
        ))


# =========================
# ANVILBOT WINDOW SYSTEM
# =========================

class AnvilWindow:

    def __init__(self):
        self.root = None
        self._display = ""
        self._title = "AnvilBot"
        self._size = (500, 300)
        self._bg = "white"
        self._color = "black"
        self._buttons = []

    def __call__(self):
        if self.root is not None:
            return

        self.root = tk.Tk()
        self.root.title(self._title)
        self.root.geometry(f"{self._size[0]}x{self._size[1]}")
        self.root.configure(bg=self._bg)

        self.label = tk.Label(
            self.root,
            text=self._display,
            font=("Arial", 20),
            bg=self._bg,
            fg=self._color
        )
        self.label.pack(pady=20)

        for button in self._buttons:
            self._create_button(*button)

        self.root.protocol("WM_DELETE_WINDOW", self.close)
        self.root.mainloop()

    # DISPLAY

    @property
    def display(self):
        return self._display

    @display.setter
    def display(self, value):
        self._display = str(value)

        if self.root:
            self.label.config(text=self._display)

    # TITLE

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        self._title = str(value)

        if self.root:
            self.root.title(self._title)

    # SIZE

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        self._size = value

        if self.root:
            self.root.geometry(
                f"{value[0]}x{value[1]}"
            )

    # BACKGROUND

    @property
    def bg(self):
        return self._bg

    @bg.setter
    def bg(self, value):
        self._bg = value

        if self.root:
            self.root.configure(bg=value)
            self.label.configure(bg=value)

    # TEXT COLOR

    @property
    def color(self):
        return self._color

    @color.setter
    def color(self, value):
        self._color = value

        if self.root:
            self.label.configure(fg=value)

    # BUTTONS

    def _create_button(self, text, command):
        button = tk.Button(
            self.root,
            text=text,
            command=command,
            font=("Arial", 12)
        )
        button.pack(pady=5)

    def button(self, text, command=None):
        self._buttons.append((text, command))

        if self.root:
            self._create_button(text, command)

    # CLOSE

    def close(self):
        if self.root:
            self.root.destroy()
            self.root = None


win = AnvilWindow()
