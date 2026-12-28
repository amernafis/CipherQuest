from textwrap import fill

import customtkinter as ctk
from components.header import StageHeader
from components.step_wizard import StepWizard
import theme

class StagePage(ctk.CTkFrame):
    stage_number = 0
    title = ""
    description = ""
    steps = []
    card_width = 740
    card_height = 620

    def __init__(self, master, state, on_complete, on_game_over):
        super().__init__(master, fg_color=theme.BG)

        self.state = state
        self.on_complete = on_complete
        self.on_game_over = on_game_over
        self.data = {}

        self.card = ctk.CTkFrame(
            self,
            width=self.card_width,
            height=self.card_height,
            fg_color=theme.PANEL,
            border_width=2,
            border_color=theme.ACCENT,
            corner_radius=0
        )
        self.card.place(relx=0.5, rely=0.5, anchor="center")
        # self.card.pack_propagate(False)

        # Header
        StageHeader(self.card, self.state, self.stage_number).pack(fill="x")

        # Main Content
        self.content = ctk.CTkFrame(self.card, fg_color="transparent")
        self.content.pack(fill="x", padx=32, pady=32)
        ctk.CTkLabel(
            self.content,
            text=f"STAGE {self.stage_number}: {self.title}",
            font=theme.font(28, True),
            text_color=theme.TEXT,
            anchor="w"
        ).pack(fill="x")
        ctk.CTkLabel(
            self.content,
            text=self.description,
            font=theme.font(12),
            text_color=theme.MUTED,
            anchor="w",
            justify="left",
            wraplength=600
        ).pack(fill="x")

        self.wizard = StepWizard(
            self.content,
            self.steps,
            self.state,
            self.data,
            on_finish=self.on_finish
        )
        self.wizard.pack(fill="both", expand=True)

        self.state.connect(self.on_time_end)

    def on_finish(self):
        self.state.stop_timer()
        self.on_complete(self.data)

    def on_time_end(self):
        if self.state.time_expired:
            self.wizard.lock("TIMES UP!")
            self.after(1500, self.on_game_over)

