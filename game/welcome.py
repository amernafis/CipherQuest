from cProfile import label
from pydoc import text
from textwrap import fill

import customtkinter as ctk
from components import theme

LEVELS = {
    "Easy": "Small primes\nOne-block message\n3 hints",
    "Medium": "Larger primes\nMulti-block message\n1 hint",
    "Hard": "CBC mode + IV\nHidden tampering\nNo hints",
}

class WelcomePage(ctk.CTkFrame):
    def __init__(self, master, on_start):
        super().__init__(master)

        self.configure(theme.BG)
        self.level_buttons: dict[str, ctk.CTkButton] = {}
        self.level = "Easy"
        self.on_start = on_start

        self.card = ctk.CTkFrame(
            self,
            width=740,
            height=620,
            fg_color=theme.PANEL,
            border_width=2,
            border_color=theme.ACCENT,
            corner_radius=0
        )
        self.card.place(relx=0.5, rely=0.5, anchor="center")
        self.card.pack_propagate(False)

        # Header
        header = ctk.CTkFrame(
            self.card,
            fg_color=theme.BG,
            border_width=2,
            border_color=theme.ACCENT,
            corner_radius=0,
        )
        header.pack(fill="x") 
        header.grid_columnconfigure((0, 1, 2), weight=1)

        ctk.CTkLabel(
            header,
            text="SPY TERMINAL // WELCOME",
            font=theme.font(14, True),
            text_color=theme.ACCENT,
        ).pack(side="left", padx=18, pady=14)
        ctk.CTkLabel(
            header,
            text="CSC669 - Cryptographic Algorithms",
            font=theme.font(12),
            text_color=theme.MUTED,
        ).pack(side="right", padx=18, pady=14)

        # Main Content
        content = ctk.CTkFrame(self.card, fg_color="transparent")
        content.pack(fill="x", padx=32)

        ctk.CTkLabel(
            content,
            text="WELCOME TO SPY TERMINAL",
            font=theme.font(34, True),
            text_color=theme.TEXT,
            anchor="w"
        ).pack(fill="x", pady=(24, 0))
        ctk.CTkLabel(
            content,
            text="Enter your spy code name and select the game difficulty.",
            font=theme.font(12),
            text_color=theme.MUTED,
            anchor="w",
            justify="left",
            wraplength=600
        ).pack(fill="x")


        # Player Name
        ctk.CTkLabel(
            content,
            text="AGENT NAME",
            font=theme.font(12, True),
            text_color=theme.ACCENT,
            anchor="w"
        ).pack(fill="x", pady=(24, 2))
        self.name_input = ctk.CTkEntry(
            content,
            height=52,
            font=theme.font(16, True),
            fg_color=theme.PANEL,
            border_color=theme.ACCENT,
            border_width=1,
            text_color=theme.TEXT,
            placeholder_text="Enter Your Agent Name (E.g. SPY007)",
            corner_radius=3
        )
        self.name_input.pack(fill="x")
        self.name_input_message = ctk.CTkLabel(
            content,
            text="Your name will be saved on the leaderboard.",
            font=theme.font(11),
            text_color=theme.MUTED,
            anchor="w"
        )
        self.name_input_message.pack(fill="x", pady=(6, 0))
        self.name_input.bind("<Return>", lambda event: self.start())

        # Player Difficulty
        ctk.CTkLabel(
            content,
            text="SELECT DIFFICULTY",
            font=theme.font(12, True),
            text_color=theme.ACCENT,
            anchor="w"
        ).pack(fill="x", pady=(24, 2))

        difficulty_row = ctk.CTkFrame(content, fg_color="transparent")
        difficulty_row.pack(fill="x")
        for column, (name, desc) in enumerate(LEVELS.items()):
            difficulty_row.grid_columnconfigure(column, weight=1, uniform="level")

            button = ctk.CTkButton(
                difficulty_row,
                text=f"{name.upper()}\n\n{desc}",
                height=110,
                font=theme.font(12),
                fg_color=theme.PANEL,
                hover_color=theme.SELECTED,
                border_width=2,
                border_color=theme.ACCENT_DIM,
                text_color=theme.TEXT,
                corner_radius=3,
                command=lambda n=name: self.select_difficulty(n)
            )
            button.grid(row=0, column=column, sticky="we", padx=4)
            self.level_buttons[name] = button
        self.select_difficulty(self.level)

        # Submit
        footer = ctk.CTkFrame(self.card, fg_color="transparent")
        footer.pack(fill="x", side="bottom", padx=32, pady=(0, 28))
        
        instructions = ctk.CTkFrame(footer, fg_color="transparent")
        instructions.pack(side="left", anchor="sw")
        steps = [
            "\u2022 Complete all Five (5) cryptography stages.",
            "\u2022 Complete the missions before the timer ends.",
            "\u2022 Generate RSA Keys and exchange the DES Key.",
            "\u2022 Encrypt messages using DES and verify integrity using MD5.",

        ]
        ctk.CTkLabel(
            instructions,
            text="GAME INSTRUCTIONS",
            font=theme.font(12, True),
            text_color=theme.ACCENT,
            anchor="w"
        ).pack(fill="x")
        for step in steps:
            ctk.CTkLabel(
                instructions,
                text=step,
                font=theme.font(11),
                text_color=theme.MUTED,
                anchor="w",
                height=18,
            ).pack(fill="x")

        ctk.CTkButton(
            footer,
            text="START MISSION",
            width=220,
            height=56,
            font=theme.font(14, True),
            fg_color=theme.ACCENT,
            hover_color=theme.ACCENT_HOVER,
            text_color=theme.PANEL,
            corner_radius=3,
            command=self.start
        ).pack(side="right", anchor="s")

    def select_difficulty(self, selected):
        self.level = selected
        for key, button in self.level_buttons.items():
            isSelected = key == selected
            button.configure(
                fg_color=isSelected and theme.SELECTED or theme.PANEL,
                border_color=isSelected and theme.ACCENT or theme.ACCENT_DIM,
                text_color=isSelected and theme.ACCENT or theme.TEXT
            )
                
    def start(self):
        name = self.name_input.get().strip()

        if not name:
            self.name_input_message.configure(
                text="Enter a name first!",
                text_color=theme.DANGER
            )
            return
        else:
            self.on_start(name.upper(), self.level)