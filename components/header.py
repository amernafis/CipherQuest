import customtkinter as ctk
from components import theme

class StageHeader(ctk.CTkFrame):
    def __init__(self, master, card, state, stage_number):
        super().__init__(master)

        self.state = state

        header = ctk.CTkFrame(
            card,
            fg_color=theme.BG,
            border_width=2,
            border_color=theme.ACCENT,
            corner_radius=0,
        )
        header.pack(fill="x")

        header.grid_columnconfigure(0, weight=12)
        header.grid_columnconfigure(1, weight=1)
        header.grid_columnconfigure(2, weight=1)
        header.grid_columnconfigure(3, weight=1)

        ctk.CTkLabel(
            header,
            text=f"SPY TERMINAL // STAGE_{stage_number}",
            font=theme.font(14, True),
            text_color=theme.ACCENT,
        ).grid(row=0, column=0, sticky="w", padx=18, pady=14)
        
        diff_box, _ = self.stat(
            header, 
            "DIFFICULTY: ", self.state.difficulty
        )
        diff_box.grid(row=0, column=1, padx=6, pady=14)
        score_box, self.score = self.stat(
            header, 
            "SCORE: ", f"{self.state.score} PTS"
        )
        score_box.grid(row=0, column=2, padx=6, pady=14)
        timer_box, self.timer = self.stat(
            header, 
            "TIMER: ", self.format_time(), 
            value_color=theme.ACCENT, size=14
        )
        timer_box.grid(row=0, column=3, sticky="e", padx=(6, 18), pady=14)

        self.state.subscribe(self.refresh)
        self.bind("<Destroy>", self.on_destroy)
    
    def stat(self, parent, key_text, value_text, value_color=theme.TEXT, size=12):
        box = ctk.CTkFrame(parent, fg_color="transparent")
        ctk.CTkLabel(
            box, text=key_text, font=theme.font(size, False), text_color=theme.MUTED
        ).pack(side="left")
        value_lbl = ctk.CTkLabel(
            box, text=value_text, font=theme.font(size, True), text_color=value_color
        )
        value_lbl.pack(side="left")
        return box, value_lbl
    
    def format_time(self):
        minutes, seconds = divmod(self.state.time_left, 60)
        return f"{minutes:02d}:{seconds:02d}"

    def refresh(self):
        self.score.configure(
            text=f"{self.state.score} PTS"
        )

        self.timer.configure(
            text=self.format_time(),
            text_color=(
                theme.DANGER
                if self.state.time_left <= 30
                else theme.ACCENT
            )
        )

    def on_destroy(self, event):
        if event.widget == self:
            self.state.unsubscribe(self.refresh)
