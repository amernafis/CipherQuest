import customtkinter as ctk
import theme


class GameOverPage(ctk.CTkFrame):
    def __init__(self, master, state, on_restart, reason="TIME EXPIRED"):
        super().__init__(master, fg_color=theme.BG)

        card = ctk.CTkFrame(
            self, 
            width=740,
            height=620,
            fg_color=theme.PANEL,
            border_width=2, 
            border_color=theme.DANGER, 
            corner_radius=0
        )
        card.pack_propagate(False)
        card.place(relx=0.5, rely=0.5, anchor="center")

        # Header
        header = ctk.CTkFrame(
            card, 
            fg_color=theme.BG, 
            border_width=2,  
            border_color=theme.DANGER, 
            corner_radius=0
        )
        header.pack(fill="x")
        ctk.CTkLabel(
            header, 
            text="SPY TERMINAL // MISSION FAILED",
            font=theme.font(14, True), text_color=theme.DANGER,
        ).pack(side="left", padx=18, pady=14)


        # Title
        ctk.CTkLabel(
            card, 
            text="GAME OVER", 
            font=theme.font(48, True),
            text_color=theme.DANGER
        ).pack(pady=(48, 4))
        ctk.CTkLabel(
            card, 
            text=f"{reason}. Your cover has been blown.",
            font=theme.font(13), 
            text_color=theme.MUTED
        ).pack()


        stats = [
            ("AGENT", state.name),
            ("DIFFICULTY", state.difficulty.upper()),
            ("SCORE", f"{state.score} PTS"),
        ]

        box = ctk.CTkFrame(
            card, 
            width=360, 
            height=150, 
            fg_color="transparent"
        )
        box.pack_propagate(False)
        box.pack(pady=36)

        for label, value in stats:
            row = ctk.CTkFrame(box, fg_color="transparent")
            row.pack(fill="x", pady=4)
            ctk.CTkLabel(
                row, 
                text=label, 
                font=theme.font(13),
                text_color=theme.MUTED
            ).pack(side="left")
            ctk.CTkLabel(
                row, 
                text=value, 
                font=theme.font(13, True),
                text_color=theme.TEXT
            ).pack(side="right")

        ctk.CTkButton(
            card, 
            text="RESTART", 
            width=220, 
            height=56, 
            font=theme.font(14, True),
            fg_color=theme.ACCENT, 
            hover_color=theme.ACCENT_HOVER,
            text_color=theme.PANEL, 
            corner_radius=3, 
            command=on_restart,
        ).pack(pady=(10, 0))