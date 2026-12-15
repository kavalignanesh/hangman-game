
import tkinter as tk
from tkinter import ttk

from hangman.core.game_engine import HangmanGame
from hangman.core.word_selector import get_random_word, get_categories
from hangman.core.stats_manager import (
    load_stats,
    record_game,
    get_win_percentage
)


BG = "#101827"
PANEL = "#1B293B"
CARD = "#26364A"
ACCENT = "#38BDF8"
TEXT = "#F1F5F9"
MUTED = "#94A3B8"
GREEN = "#22C55E"
RED = "#F87171"
BUTTON = "#334155"


class HangmanApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Hangman | Word Challenge")
        self.root.geometry("1000x700")
        self.root.minsize(850, 620)
        self.root.configure(bg=BG)

        self.game = None
        self.stats = load_stats()
        self.score = self.stats["score"]
        self.keyboard_buttons = {}

        self.difficulty_var = tk.StringVar(value="Easy")
        self.category_var = tk.StringVar(value="Random")

        self.setup_style()
        self.show_home()
        self.root.bind("<KeyPress>", self.handle_keyboard)

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TCombobox",
            fieldbackground=PANEL,
            background=PANEL,
            foreground=TEXT,
            arrowcolor=ACCENT,
            padding=8
        )

        style.map(
            "TCombobox",
            fieldbackground=[("readonly", PANEL)],
            foreground=[("readonly", TEXT)]
        )

        style.configure(
            "Game.Horizontal.TProgressbar",
            troughcolor="#26364A",
            background=ACCENT,
            bordercolor="#26364A",
            lightcolor=ACCENT,
            darkcolor=ACCENT,
            thickness=12
        )

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def make_button(
        self, parent, text, command,
        color=ACCENT, foreground=BG
    ):
        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg=foreground,
            activebackground=color,
            activeforeground=foreground,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=22,
            pady=10
        )

    def show_home(self):
        self.clear_screen()
        self.keyboard_buttons = {}
        self.stats = load_stats()
        self.score = self.stats["score"]

        container = tk.Frame(self.root, bg=BG)
        container.pack(fill="both", expand=True, padx=40, pady=25)

        header = tk.Frame(container, bg=BG)
        header.pack(fill="x")

        tk.Label(
            header,
            text="HANGMAN",
            font=("Segoe UI", 30, "bold"),
            fg=ACCENT,
            bg=BG
        ).pack(side="left")

        tk.Label(
            header,
            text=f"SCORE  {self.score}",
            font=("Segoe UI", 12, "bold"),
            fg=GREEN,
            bg=BG
        ).pack(side="right", pady=15)

        hero = tk.Frame(container, bg=PANEL)
        hero.pack(fill="both", expand=True, pady=25)

        tk.Label(
            hero,
            text="WELCOME TO",
            font=("Segoe UI", 12, "bold"),
            fg=MUTED,
            bg=PANEL
        ).pack(pady=(25, 5))

        tk.Label(
            hero,
            text="HANGMAN",
            font=("Segoe UI", 42, "bold"),
            fg=ACCENT,
            bg=PANEL
        ).pack(pady=3)

        tk.Label(
            hero,
            text="THE WORD CHALLENGE",
            font=("Segoe UI", 13, "bold"),
            fg=TEXT,
            bg=PANEL
        ).pack(pady=5)

        tk.Label(
            hero,
            text="Guess the hidden word before your attempts run out.",
            font=("Segoe UI", 11),
            fg=MUTED,
            bg=PANEL
        ).pack(pady=8)

        settings = tk.Frame(hero, bg=PANEL)
        settings.pack(pady=12)

        tk.Label(
            settings,
            text="DIFFICULTY",
            font=("Segoe UI", 9, "bold"),
            fg=MUTED,
            bg=PANEL
        ).grid(row=0, column=0, padx=12, pady=8)

        ttk.Combobox(
            settings,
            textvariable=self.difficulty_var,
            values=["Easy", "Medium", "Hard"],
            state="readonly",
            width=15
        ).grid(row=1, column=0, padx=12)

        tk.Label(
            settings,
            text="CATEGORY",
            font=("Segoe UI", 9, "bold"),
            fg=MUTED,
            bg=PANEL
        ).grid(row=0, column=1, padx=12, pady=8)

        categories = ["Random"] + [
            category.title() for category in get_categories()
        ]

        ttk.Combobox(
            settings,
            textvariable=self.category_var,
            values=categories,
            state="readonly",
            width=15
        ).grid(row=1, column=1, padx=12)

        self.make_button(
            hero,
            "▶  PLAY GAME",
            self.start_new_game
        ).pack(pady=(18, 8))

        navigation = tk.Frame(hero, bg=PANEL)
        navigation.pack(pady=5)

        self.make_button(
            navigation,
            "HOW TO PLAY",
            self.show_instructions,
            BUTTON,
            TEXT
        ).pack(side="left", padx=6)

        self.make_button(
            navigation,
            "STATISTICS",
            self.show_statistics,
            BUTTON,
            TEXT
        ).pack(side="left", padx=6)

        tk.Label(
            container,
            text="Choose your challenge. Test your vocabulary. Have fun!",
            font=("Segoe UI", 9),
            fg=MUTED,
            bg=BG
        ).pack(pady=(0, 5))

    def show_instructions(self):
        self.clear_screen()

        container = tk.Frame(self.root, bg=BG)
        container.pack(fill="both", expand=True, padx=45, pady=25)

        header = tk.Frame(container, bg=BG)
        header.pack(fill="x", pady=(0, 15))

        self.make_button(
            header,
            "← BACK TO HOME",
            self.show_home,
            BUTTON,
            TEXT
        ).pack(side="left")

        tk.Label(
            header,
            text="HOW TO PLAY",
            font=("Segoe UI", 24, "bold"),
            fg=ACCENT,
            bg=BG
        ).pack(side="right")

        panel = tk.Frame(container, bg=PANEL)
        panel.pack(fill="both", expand=True)

        instructions = [
            ("01", "Choose your difficulty",
             "Select Easy, Medium or Hard before starting."),
            ("02", "Choose a category",
             "Pick Animals, Technology, Food, Nature or Random."),
            ("03", "Guess the hidden word",
             "Select letters using the on-screen or physical keyboard."),
            ("04", "Watch your attempts",
             "Every incorrect guess adds a part to the Hangman drawing."),
            ("05", "Win the challenge",
             "Reveal every letter before your attempts run out.")
        ]

        for number, heading, description in instructions:
            row = tk.Frame(panel, bg=PANEL)
            row.pack(fill="x", padx=25, pady=12)

            tk.Label(
                row,
                text=number,
                font=("Segoe UI", 15, "bold"),
                fg=ACCENT,
                bg=PANEL
            ).pack(side="left", padx=(5, 18))

            details = tk.Frame(row, bg=PANEL)
            details.pack(side="left", fill="x", expand=True)

            tk.Label(
                details,
                text=heading,
                font=("Segoe UI", 12, "bold"),
                fg=TEXT,
                bg=PANEL
            ).pack(anchor="w")

            tk.Label(
                details,
                text=description,
                font=("Segoe UI", 10),
                fg=MUTED,
                bg=PANEL,
                wraplength=650,
                justify="left"
            ).pack(anchor="w", pady=3)

    def show_statistics(self):
        self.clear_screen()
        self.stats = load_stats()

        container = tk.Frame(self.root, bg=BG)
        container.pack(fill="both", expand=True, padx=35, pady=20)

        # Dedicated header row keeps navigation visible.
        header = tk.Frame(container, bg=BG)
        header.pack(fill="x", pady=(0, 15))

        self.make_button(
            header,
            "← BACK TO HOME",
            self.show_home,
            BUTTON,
            TEXT
        ).pack(side="left")

        tk.Label(
            header,
            text="PLAYER STATISTICS",
            font=("Segoe UI", 23, "bold"),
            fg=ACCENT,
            bg=BG
        ).pack(side="right", padx=5)

        panel = tk.Frame(container, bg=PANEL)
        panel.pack(fill="both", expand=True)

        win_rate = get_win_percentage(self.stats)

        statistics = [
            ("GAMES PLAYED", self.stats["games_played"], ACCENT),
            ("TOTAL WINS", self.stats["wins"], GREEN),
            ("TOTAL LOSSES", self.stats["losses"], RED),
            ("WIN PERCENTAGE", f"{win_rate}%", ACCENT),
            ("CURRENT STREAK", self.stats["current_streak"], GREEN),
            ("BEST STREAK", self.stats["best_streak"], GREEN),
            ("TOTAL SCORE", self.stats["score"], ACCENT),
            ("HIGH SCORE", self.stats["high_score"], GREEN)
        ]

        grid = tk.Frame(panel, bg=PANEL)
        grid.pack(expand=True, padx=20, pady=15)

        for index, (label, value, color) in enumerate(statistics):
            card = tk.Frame(
                grid,
                bg=CARD,
                padx=22,
                pady=14
            )

            card.grid(
                row=index // 2,
                column=index % 2,
                padx=10,
                pady=8,
                sticky="nsew"
            )

            tk.Label(
                card,
                text=label,
                font=("Segoe UI", 9, "bold"),
                fg=MUTED,
                bg=CARD
            ).pack()

            tk.Label(
                card,
                text=str(value),
                font=("Segoe UI", 22, "bold"),
                fg=color,
                bg=CARD
            ).pack(pady=(4, 0))

    def start_new_game(self):
        difficulty = self.difficulty_var.get().lower()
        category = self.category_var.get().lower()

        word = get_random_word(difficulty, category)
        self.game = HangmanGame(word)

        self.show_game()

    def show_game(self):
        self.clear_screen()
        self.keyboard_buttons = {}

        header = tk.Frame(self.root, bg=BG)
        header.pack(fill="x", padx=30, pady=(15, 8))

        tk.Label(
            header,
            text="HANGMAN",
            font=("Segoe UI", 25, "bold"),
            fg=ACCENT,
            bg=BG
        ).pack(side="left")

        self.score_label = tk.Label(
            header,
            text=f"SCORE  {self.score}",
            font=("Segoe UI", 11, "bold"),
            fg=GREEN,
            bg=BG
        )
        self.score_label.pack(side="right", pady=8)

        settings = tk.Frame(self.root, bg=PANEL)
        settings.pack(fill="x", padx=30, pady=7)

        tk.Label(
            settings,
            text=f"LEVEL: {self.difficulty_var.get().upper()}",
            font=("Segoe UI", 9, "bold"),
            fg=MUTED,
            bg=PANEL
        ).pack(side="left", padx=15, pady=12)

        tk.Label(
            settings,
            text=f"CATEGORY: {self.category_var.get().upper()}",
            font=("Segoe UI", 9, "bold"),
            fg=MUTED,
            bg=PANEL
        ).pack(side="left", padx=15)

        self.make_button(
            settings,
            "NEW GAME",
            self.start_new_game
        ).pack(side="right", padx=10, pady=7)

        content = tk.Frame(self.root, bg=BG)
        content.pack(fill="both", expand=True, padx=30, pady=(8, 12))

        left = tk.Frame(content, bg=PANEL)
        left.pack(side="left", fill="both", expand=True, padx=(0, 8))

        tk.Label(
            left,
            text="YOUR CHALLENGE",
            font=("Segoe UI", 10, "bold"),
            fg=MUTED,
            bg=PANEL
        ).pack(pady=(14, 3))

        self.canvas = tk.Canvas(
            left,
            width=340,
            height=270,
            bg=PANEL,
            highlightthickness=0
        )
        self.canvas.pack(pady=2)

        self.attempts_label = tk.Label(
            left,
            text="ATTEMPTS LEFT: 6",
            font=("Segoe UI", 11, "bold"),
            fg=ACCENT,
            bg=PANEL
        )
        self.attempts_label.pack(pady=(5, 4))

        self.progress = ttk.Progressbar(
            left,
            orient="horizontal",
            length=250,
            mode="determinate",
            maximum=6,
            style="Game.Horizontal.TProgressbar"
        )
        self.progress.pack(pady=(3, 12))

        right = tk.Frame(content, bg=PANEL)
        right.pack(side="right", fill="both", expand=True, padx=(8, 0))

        tk.Label(
            right,
            text="GUESS THE WORD",
            font=("Segoe UI", 10, "bold"),
            fg=MUTED,
            bg=PANEL
        ).pack(pady=(17, 7))

        self.word_label = tk.Label(
            right,
            text="",
            font=("Consolas", 25, "bold"),
            fg=TEXT,
            bg=PANEL
        )
        self.word_label.pack(pady=9)

        self.result_banner = tk.Label(
            right,
            text="",
            font=("Segoe UI", 11, "bold"),
            fg=TEXT,
            bg=PANEL,
            padx=12,
            pady=7
        )
        self.result_banner.pack(pady=3)

        self.message_label = tk.Label(
            right,
            text="Choose a letter to begin!",
            font=("Segoe UI", 9),
            fg=ACCENT,
            bg=PANEL
        )
        self.message_label.pack(pady=5)

        tk.Label(
            right,
            text="AVAILABLE LETTERS",
            font=("Segoe UI", 8, "bold"),
            fg=MUTED,
            bg=PANEL
        ).pack(pady=(10, 7))

        keyboard = tk.Frame(right, bg=PANEL)
        keyboard.pack(padx=8)

        for letters in ["QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"]:
            row_frame = tk.Frame(keyboard, bg=PANEL)
            row_frame.pack(pady=3)

            for letter in letters:
                button = tk.Button(
                    row_frame,
                    text=letter,
                    width=3,
                    height=1,
                    font=("Segoe UI", 9, "bold"),
                    bg=BUTTON,
                    fg=TEXT,
                    activebackground=ACCENT,
                    activeforeground=BG,
                    disabledforeground=TEXT,
                    relief="flat",
                    cursor="hand2",
                    command=lambda char=letter.lower(): self.make_guess(char)
                )
                button.pack(side="left", padx=2)
                self.keyboard_buttons[letter.lower()] = button

        controls = tk.Frame(right, bg=PANEL)
        controls.pack(pady=12)

        self.play_again_button = self.make_button(
            controls,
            "PLAY AGAIN",
            self.start_new_game,
            color=GREEN
        )

        self.home_button = self.make_button(
            controls,
            "HOME",
            self.show_home,
            color=BUTTON,
            foreground=TEXT
        )
        self.home_button.pack(side="left", padx=5)

        self.update_display()

    def draw_hangman(self):
        self.canvas.delete("all")

        mistakes = self.game.max_attempts - self.game.remaining_attempts

        self.canvas.create_line(
            45, 245, 210, 245, fill=TEXT, width=5
        )
        self.canvas.create_line(
            90, 245, 90, 25, fill=TEXT, width=5
        )
        self.canvas.create_line(
            90, 25, 210, 25, fill=TEXT, width=5
        )
        self.canvas.create_line(
            210, 25, 210, 55, fill=TEXT, width=4
        )

        parts = [
            lambda: self.canvas.create_oval(
                185, 55, 235, 105, outline=ACCENT, width=4
            ),
            lambda: self.canvas.create_line(
                210, 105, 210, 180, fill=ACCENT, width=4
            ),
            lambda: self.canvas.create_line(
                210, 125, 175, 160, fill=ACCENT, width=4
            ),
            lambda: self.canvas.create_line(
                210, 125, 245, 160, fill=ACCENT, width=4
            ),
            lambda: self.canvas.create_line(
                210, 180, 175, 225, fill=ACCENT, width=4
            ),
            lambda: self.canvas.create_line(
                210, 180, 245, 225, fill=ACCENT, width=4
            )
        ]

        for part in parts[:mistakes]:
            part()

    def make_guess(self, letter):
        if not self.game or self.game.is_over():
            return

        result = self.game.guess(letter)
        button = self.keyboard_buttons.get(letter)

        if result == "correct":
            if button:
                button.config(state="disabled", bg=GREEN, fg=BG)

            self.message_label.config(
                text="Great guess! Keep going!",
                fg=GREEN
            )

        elif result == "incorrect":
            if button:
                button.config(state="disabled", bg=RED, fg=BG)

            self.message_label.config(
                text="Not quite! Try another letter.",
                fg=RED
            )

        elif result == "duplicate":
            self.message_label.config(
                text="You already guessed that letter.",
                fg=RED
            )
            return

        elif result == "invalid":
            self.message_label.config(
                text="Please enter a valid letter.",
                fg=RED
            )
            return

        self.update_display()

        if self.game.is_won():
            self.stats = record_game(won=True)
            self.score = self.stats["score"]

            self.score_label.config(text=f"SCORE  {self.score}")

            self.result_banner.config(
                text="YOU WON!  ★",
                fg=GREEN,
                bg="#163B32"
            )

            self.message_label.config(
                text=f"The word was {self.game.word.upper()}!",
                fg=GREEN
            )

            self.finish_game()

        elif self.game.is_lost():
            self.stats = record_game(won=False)
            self.score = self.stats["score"]

            self.score_label.config(text=f"SCORE  {self.score}")

            self.result_banner.config(
                text="GAME OVER",
                fg=RED,
                bg="#49252D"
            )

            self.word_label.config(
                text=self.game.word.upper(),
                fg=RED
            )

            self.message_label.config(
                text="Better luck next time!",
                fg=RED
            )

            self.finish_game()

    def update_display(self):
        self.word_label.config(
            text=self.game.get_display_word().upper(),
            fg=TEXT
        )

        remaining = self.game.remaining_attempts

        self.attempts_label.config(
            text=f"ATTEMPTS LEFT: {remaining}",
            fg=GREEN if remaining > 3 else RED
        )

        self.progress.configure(value=remaining)
        self.draw_hangman()

    def finish_game(self):
        for button in self.keyboard_buttons.values():
            button.config(state="disabled")

        self.play_again_button.pack(side="left", padx=5)

    def handle_keyboard(self, event):
        if not self.game or not self.keyboard_buttons:
            return

        letter = event.char.lower()

        if letter in self.keyboard_buttons:
            button = self.keyboard_buttons[letter]

            if str(button["state"]) == "normal":
                self.make_guess(letter)


def main():
    root = tk.Tk()
    HangmanApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
