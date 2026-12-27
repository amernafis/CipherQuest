import customtkinter as ctk
from components import theme
from components.header import StageHeader
from components.step_wizard import StepWizard

class Stage1Page(ctk.CTkFrame):
    def __init__(self, master, state, on_complete=None):
        super().__init__(master)

        self.configure(theme.BG)
        self.state = state
        self.current_step = 0
        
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
        self.header = StageHeader(self, self.card, self.state, 1)

        # Main Content
        self.content = ctk.CTkFrame(self.card, fg_color="transparent")
        self.content.pack(fill="x", padx=32)
        ctk.CTkLabel(
            self.content,
            text="STAGE 1: RSA KEY GENERATION",
            font=theme.font(28, True),
            text_color=theme.TEXT,
            anchor="w"
        ).pack(fill="x", pady=(24, 0))

        self.wizard = StepWizard(
            self.card,
            on_next=self.next_step,
            on_previous=self.previous_step
        )
        self.wizard.pack(fill="both", expand=True)


    def show_step(self):
        self.steps = {
            "PRIME IDENTIFICATION": "Identify two prime numbers for RSA key generation.",
            "RSA PARAMETERS": "Calculate the RSA modulus and Euler's totient.",
            "PUBLIC EXPONENT": "Select a valid public exponent.",
            "PRIVATE EXPONENT": "Calculate the private exponent using the Extended Euclidean Algorithm.",
            "RESULTS": "Review your generated RSA key pair."
        }
        self.step_body = self.wizard.show_step(
            title=f"STEP {self.current_step + 1:02d} // {self.steps[self.current_step]}",
            description=self.steps[self.steps[self.current_step]],
            current_step=self.current_step,
            total_steps=len(self.steps)
        )

        if self.current_step == 0:
            self.prime_step()
        elif self.current_step == 1:
            self.parameters_step()
        elif self.current_step == 2:
            self.public_exponent_step()
        elif self.current_step == 3:
            self.private_exponent_step()
        elif self.current_step == 4:
            self.results_step()

        self.refresh_navigation()

    def next_step(self):
        if self.state.time_expired:
            return

        if self.current_step < len(self.steps) - 1:
            self.current_step += 1
            self.show_step()
        else:
            self.finish_stage()

    def previous_step(self):
        if self.current_step > 0:
            self.current_step -= 1
            self.show_step()