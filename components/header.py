import customtkinter as ctk
import theme

class StageHeader(ctk.CTkFrame):
    def __init__(self, master, state, stage_number):
        super().__init__(
            master,
            fg_color=theme.BG,
            border_width=2,
            border_color=theme.ACCENT,
            corner_radius=0,
        )

        self.state = state

        self.grid_columnconfigure(0, weight=12)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.grid_columnconfigure(3, weight=1)

        ctk.CTkLabel(
            self,
            text=f"SPY TERMINAL // STAGE_{stage_number}",
            font=theme.font(14, True),
            text_color=theme.ACCENT,
        ).grid(row=0, column=0, sticky="w", padx=18, pady=14)
        
        diff_box, _ = self.stat(
            self, 
            "DIFFICULTY: ", self.state.difficulty
        )
        diff_box.grid(row=0, column=1, padx=6, pady=14)
        score_box, self.score = self.stat(
            self, 
            "SCORE: ", f"{self.state.score} PTS"
        )
        score_box.grid(row=0, column=2, padx=6, pady=14)
        timer_box, self.timer = self.stat(
            self, 
            "TIMER: ", self.format_time(), 
            value_color=theme.ACCENT, size=14
        )
        timer_box.grid(row=0, column=3, sticky="e", padx=(6, 18), pady=14)

        self.state.connect(self.refresh)
        self.bind("<Destroy>", self.on_destroy)
    
    def stat(self, parent, key_text, value_text, value_color=theme.TEXT, size=12):
        box = ctk.CTkFrame(parent, fg_color="transparent")
        ctk.CTkLabel(
            box, 
            text=key_text, 
            font=theme.font(size, False), 
            text_color=theme.MUTED
        ).pack(side="left")
        value = ctk.CTkLabel(
            box, 
            text=value_text, 
            font=theme.font(size, True),
            text_color=value_color
        )
        value.pack(side="left")
        return box, value
    
    def format_time(self):
        minutes, seconds = divmod(self.state.time_left, 60)
        return f"{minutes:02d}:{seconds:02d}"

    def refresh(self):
        self.score.configure(
            text=f"{self.state.score} PTS"
        )
        self.timer.configure(
            text=self.format_time(),
            text_color=(self.state.time_left <= 30 and theme.DANGER or theme.ACCENT)
        )

    def on_destroy(self, event):
        self.state.disconnect(self.refresh)
        super().destroy()
