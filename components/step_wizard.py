
from textwrap import fill

import customtkinter as ctk

import theme


class StepWizard(ctk.CTkFrame):
    def __init__(self, master, steps, state, data, on_finish):
        super().__init__(master, fg_color="transparent", height=0)

        self.steps = steps
        self.state = state
        self.data = data
        self.on_finish = on_finish

        self.index = 0
        self.current = None
        self.cache = {}
        self.locked = False

        self.card = ctk.CTkFrame(
            self,
            fg_color=theme.PANEL,
            border_width=2,
            border_color=theme.ACCENT,
            corner_radius=0
        )
        self.card.pack(fill="x", pady=(16, 0))

        # Progress bar
        progress = ctk.CTkFrame(self.card, fg_color="transparent", width=1, height=4)
        progress.pack(fill="x", padx=16, pady=(24, 0))
        
        self.bars = []
        for _ in steps:
            bar = ctk.CTkFrame(progress, width=1, height=4, corner_radius=0)
            bar.pack(side="left", fill="x", expand=True, padx=2)
            self.bars.append(bar)

        
        # Heading
        self.title_label = ctk.CTkLabel(
            self.card, 
            text="", 
            font=theme.font(18, True),
            text_color=theme.TEXT, 
            anchor="w"
        )
        self.title_label.pack(fill="x", padx=16, pady=(18, 0))
        self.description_label = ctk.CTkLabel(
            self.card, 
            text="", 
            font=theme.font(12), 
            text_color=theme.MUTED,
            anchor="w", 
            justify="left",
            wraplength=880
        )
        self.description_label.pack(fill="x", padx=16, pady=(0, 16))


        # Content
        self.body = ctk.CTkFrame(self.card, fg_color="transparent")
        self.body.pack(fill="both", padx=32)
    
        # Navigation
        navigation = ctk.CTkFrame(self.card, fg_color="transparent")
        navigation.pack(side="bottom", fill="x", padx=16, pady=20)
        self.prev_button = ctk.CTkButton(
            navigation, 
            text="< PREVIOUS", 
            width=160, 
            height=42, 
            font=theme.font(12, True),
            border_width=1, 
            corner_radius=3, 
            command=self.previous,
            text_color_disabled=theme.ACCENT_DIM,
        )
        self.prev_button.pack(side="left")

        self.next_button = ctk.CTkButton(
            navigation, 
            text="NEXT >", 
            width=160, 
            height=42, 
            font=theme.font(12, True),
            border_width=1, 
            corner_radius=3, 
            command=self.next,
            text_color_disabled=theme.ACCENT_DIM,
        ) 
        self.next_button.pack(side="right")
        self.show_step(0)
 
    def show_step(self, index):
        if self.current is not None:
            self.current.pack_forget()
 
        self.index = index
        if index not in self.cache:
            self.cache[index] = self.steps[index](
                self.body, self.state, self.data, self.refresh_navigation
            )
        self.current = self.cache[index]
        self.current.pack(fill="both", expand=True)
 
        self.title_label.configure(text=f"{index + 1}. {self.current.title}")
        if not self.locked:
            self.description_label.configure(
                text=self.current.description, text_color=theme.MUTED
            )
        for i, bar in enumerate(self.bars):
            bar.configure(fg_color=theme.ACCENT if i <= index else theme.ACCENT_DIM)
 
        self.current.on_show()
        self.refresh_navigation()
 
    def next(self):
        if self.locked or not self.current.can_continue():
            return
        if self.index == len(self.steps) - 1:
            self.on_finish()
        else:
            self.show_step(self.index + 1)
 
    def previous(self):
        if not self.locked and self.index > 0:
            self.show_step(self.index - 1)
 
    def refresh_navigation(self):
        if self.current is None:
            return
        
        is_last = self.index == len(self.steps) - 1
        can_go_back = self.index > 0 and not self.locked
        can_go_next = not self.locked and self.current.can_continue()
 
        self.prev_button.configure(
            state="normal" if can_go_back else "disabled",
            fg_color=theme.PANEL, hover_color=theme.SELECTED,
            border_color=theme.ACCENT_DIM, text_color=theme.TEXT)
        self.next_button.configure(
            text="FINISH STAGE >" if is_last else "NEXT STEP >",
            state="normal" if can_go_next else "disabled",
            fg_color=theme.ACCENT if can_go_next else theme.PANEL,
            hover_color=theme.ACCENT_HOVER,
            border_color=theme.ACCENT if can_go_next else theme.ACCENT_DIM,
            text_color=theme.PANEL)
 
    def lock(self, message):
        self.locked = True
        self.description_label.configure(text=message, text_color=theme.DANGER)
        self.refresh_navigation()

class Step(ctk.CTkFrame):
    title = ""
    description = ""

    def __init__(self, master, state, data, on_change):
        super().__init__(master, fg_color="transparent", height=0)
        self.state = state
        self.data = data
        self.on_change = on_change
        self.build()

    def build(self):
        return 1

    def on_show(self):
        return 1

    def can_continue(self):
        return True

    def changed(self):
        self.on_change()