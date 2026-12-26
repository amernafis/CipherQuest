import customtkinter as ctk

from components import theme

class Stage1Page(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        self.configure(theme.BG)
        self.time_left = 300
        self.current_step = 0
        self.steps = [
            "PRIME IDENTIFICATION",
            "RSA PARAMETERS",
            "PUBLIC EXPONENT",
            "PRIVATE EXPONENT",
            "RESULTS"
        ]
        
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
            text="SPY TERMINAL // STAGE_1",
            font=theme.font(14, True),
            text_color=theme.ACCENT,
        ).grid(row=0, column=0, sticky="w", padx=18, pady=14)
        self.timer = ctk.CTkLabel(
            header,
            text="05:00",
            font=theme.font(16, True),
            text_color=theme.ACCENT,
        )
        self.timer.grid(row=0, column=1, padx=18, pady=14)
        ctk.CTkLabel(
            header,
            text="CSC669 - Cryptographic Algorithms",
            font=theme.font(12),
            text_color=theme.MUTED,
        ).grid(row=0, column=2, sticky="e", padx=18, pady=14)


        # Main Content
        content = ctk.CTkFrame(self.card, fg_color="transparent")
        content.pack(fill="x", padx=32)

        ctk.CTkLabel(
            content,
            text="STAGE 1: RSA KEY GENERATION",
            font=theme.font(28, True),
            text_color=theme.TEXT,
            anchor="w"
        ).pack(fill="x", pady=(24, 0))
