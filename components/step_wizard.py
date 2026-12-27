
import customtkinter as ctk

from components import theme


class StepWizard(ctk.CTkFrame):
    def __init__(self, master, on_next, on_previous):
        super().__init__(master, fg_color="transparent")

        self.on_next = on_next
        self.on_previous = on_previous

        # Step content area
        self.content = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        self.content.pack(
            fill="both",
            expand=True,
            padx=32,
            pady=(5, 0)
        )

        # Navigation
        navigation = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        navigation.pack(fill="x", padx=32, pady=20)

        self.previous_button = ctk.CTkButton(
            navigation,
            text="< PREVIOUS",
            width=145,
            height=42,
            font=theme.font(12, True),
            fg_color=theme.PANEL,
            hover_color=theme.SELECTED,
            border_width=1,
            border_color=theme.ACCENT_DIM,
            text_color=theme.TEXT,
            corner_radius=3,
            command=self.on_previous
        )
        self.previous_button.pack(side="left")

        self.next_button = ctk.CTkButton(
            navigation,
            text="NEXT STEP >",
            width=145,
            height=42,
            font=theme.font(12, True),
            fg_color=theme.ACCENT,
            hover_color=theme.ACCENT_HOVER,
            text_color=theme.PANEL,
            corner_radius=3,
            command=self.on_next
        )
        self.next_button.pack(side="right")

    # Display the shared step layout
    def show_step(self, title, description, current_step, total_steps):
        for widget in self.content.winfo_children():
            widget.destroy()

        ctk.CTkLabel(
            self.content,
            text=title,
            font=theme.font(24, True),
            text_color=theme.TEXT,
            anchor="w"
        ).pack(fill="x", pady=(18, 5))

        ctk.CTkLabel(
            self.content,
            text=description,
            font=theme.font(12),
            text_color=theme.MUTED,
            anchor="w",
            wraplength=650,
            justify="left"
        ).pack(fill="x", pady=(0, 15))

        # Progress indicator
        progress = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )
        progress.pack(fill="x", pady=(0, 15))

        for i in range(total_steps):
            color = (
                theme.ACCENT
                if i <= current_step
                else theme.ACCENT_DIM
            )

            ctk.CTkFrame(
                progress,
                height=4,
                fg_color=color,
                corner_radius=0
            ).pack(side="left", fill="x", expand=True, padx=2)

        # Return this frame for the stage-specific content
        self.step_body = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )
        self.step_body.pack(fill="both", expand=True)

        return self.step_body

    # Update navigation buttons
    def update_navigation(self, current_step, total_steps,
                          can_continue=True):

        self.previous_button.configure(
            state="normal" if current_step > 0 else "disabled"
        )

        self.next_button.configure(
            text="FINISH MISSION >"
            if current_step == total_steps - 1
            else "NEXT STEP >",
            state="normal" if can_continue else "disabled"
        )
