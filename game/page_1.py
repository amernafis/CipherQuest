import math
import random

import customtkinter as ctk
from components.game_state import PRIME_RANGES
from components.step_wizard import Step
from crypto.RSA import calculateParameters, extendedEuclidSteps, isPrime, isValidExponent
import theme
from components.stage_page import StagePage

# STEP 1

class IdentifyPrimeNumStep(Step):
    title = "IDENTIFY PRIME NUMBERS"
    description = "Identify Two (2) prime numbers to generate your RSA Key Pair"

    def build(self):
        self.data.setdefault("p", None)
        self.data.setdefault("q", None)
        self.prime_number = None

        self.number = ctk.CTkLabel(
            self,
            text="",
            font=theme.font(48, True),
            text_color=theme.ACCENT
        )
        self.number.pack(pady=5)

        self.question = ctk.CTkLabel(
            self,
            text="Is this a prime number?",
            font=theme.font(14, True),
            text_color=theme.TEXT
        )
        self.question.pack(pady=5)

        buttons = ctk.CTkFrame(self, fg_color="transparent")
        buttons.pack(pady=10)

        self.yes_button = ctk.CTkButton(
            buttons,
            text="YES",
            width=130,
            height=42,
            font=theme.font(13, True),
            fg_color=theme.ACCENT,
            hover_color=theme.ACCENT_HOVER,
            text_color=theme.PANEL,
            corner_radius=3,
            command=lambda: self.answer(True)
        )
        self.yes_button.pack(side="left", padx=10)

        self.no_button = ctk.CTkButton(
            buttons,
            text="NO",
            width=130,
            height=42,
            font=theme.font(13, True),
            fg_color=theme.PANEL,
            hover_color=theme.SELECTED,
            border_width=1,
            border_color=theme.ACCENT_DIM,
            text_color=theme.TEXT,
            corner_radius=3,
            command=lambda: self.answer(False)
        )
        self.no_button.pack(side="left", padx=10)

        self.progress_label = ctk.CTkLabel(
            self,
            text="PRIMES FOUND: 0 / 2",
            font=theme.font(12, True),
            text_color=theme.ACCENT
        )
        self.progress_label.pack()

        self.feedback_label = ctk.CTkLabel(
            self,
            text="",
            font=theme.font(12, True),
            text_color=theme.MUTED
        )
        self.feedback_label.pack()

    def on_show(self):
        if self.prime_number is None and not self.complete():
            self.generate_candidate()
        self.refresh()

    def complete(self):
        return self.data["p"] is not None and self.data["q"] is not None

    def generate_candidate(self):
        low, high = PRIME_RANGES.get(self.state.difficulty.upper(), (10, 30))
        # Exclude already-selected p and the immediate previous candidate
        excluded = {self.data["p"], self.prime_number}
        numbers = [n for n in range(low, high + 1) if n not in excluded]
        self.prime_number = random.choice(numbers)

    def answer(self, answer):
        if self.complete() or self.state.time_expired:
            return

        candidate_is_prime = isPrime(self.prime_number)
        correct = (answer == candidate_is_prime)

        if correct:
            self.state.add_score(10)
            if candidate_is_prime:
                self.feedback_label.configure(
                    text="CORRECT! PRIME IDENTIFIED [+ 10 POINTS]",
                    text_color=theme.ACCENT
                )
                if self.data["p"] is None:
                    self.data["p"] = self.prime_number
                else:
                    self.data["q"] = self.prime_number
            else:
                self.feedback_label.configure(
                    text="CORRECT! NOT A PRIME [+ 10 POINTS]",
                    text_color=theme.ACCENT
                )
        else:
            self.state.add_score(-5)
            self.feedback_label.configure(
                text="INCORRECT! [- 5 POINTS]",
                text_color=theme.DANGER
            )

        if not self.complete():
            self.generate_candidate()

        self.refresh()
        self.changed()

    def refresh(self):
        if self.complete():
            self.number.configure(text="COMPLETE")
            self.question.configure(
                text=f"Selected prime numbers: p = {self.data['p']} and q = {self.data['q']}"
            )
            self.progress_label.configure(text="2 / 2 PRIMES IDENTIFIED")
            self.yes_button.configure(state="disabled")
            self.no_button.configure(state="disabled")
            return

        self.number.configure(text=str(self.prime_number))
        found = sum(
            value is not None
            for value in (self.data["p"], self.data["q"])
        )
        self.progress_label.configure(
            text=f"PRIMES FOUND: {found} / 2"
        )

    def can_continue(self):
        return self.complete()
    
# STEP 2

class ParametersStep(Step):
    title = "RSA PARAMETERS"
    description = "Calculate the modulus n and Euler's totient phi(n)."
    
    def build(self):
        self.values_label = ctk.CTkLabel(
            self,
            text="",
            font=theme.font(12, True),
            text_color=theme.ACCENT,
            anchor="w"
        )
        self.values_label.pack(fill="x")

        self.result = ctk.CTkLabel(
            self,
            text="",
            font=theme.font(16),
            text_color=theme.TEXT,
            anchor="w",
            justify="left"
        )
        self.result.pack(fill="x")

    def on_show(self):
        p = self.data["p"]
        q = self.data["q"]
        self.values_label.configure(text=f"VALUES: p = {p}  |  q = {q}")

        n, phi = calculateParameters(p, q)
        self.data["n"] = n
        self.data["phi"] = phi

        self.result.configure(
            text=(
                f"n      = p x q       = {p} x {q} = {n}\n"
                f"phi(n) = (p-1)(q-1)  = {p - 1} x {q - 1} = {phi}"
            )
        )

    def can_continue(self):
        return (
            self.data.get("n") is not None and self.data.get("phi") is not None
        )

# STEP 3

class PublicExponentStep(Step):
    title = "PUBLIC EXPONENT"
    description = "Select a valid public exponent e for your RSA key pair."

    def build(self):
        self.data.setdefault("e", None)
        self.options = None

        self.values_label = ctk.CTkLabel(
            self,
            text="",
            font=theme.font(12, True),
            text_color=theme.ACCENT,
            anchor="w"
        )
        self.values_label.pack(fill="x")
        ctk.CTkLabel(
            self,
            text=(
                "Choose one (1) valid exponents, e where:\n\n"
                "1 < e < phi(n)\n"
                "gcd(e, phi(n)) = 1"
            ),
            font=theme.font(15, True),
            text_color=theme.TEXT,
            justify="center"
        ).pack(pady=10)

        self.options_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.options_frame.pack(pady=10)

        self.feedback = ctk.CTkLabel(
            self,
            text="",
            font=theme.font(12, True),
            text_color=theme.MUTED
        )
        self.feedback.pack(pady=10)

    def on_show(self):
        p = self.data["p"]
        q = self.data["q"]
        n = self.data["n"]
        phi = self.data["phi"]
        self.values_label.configure(text=f"VALUES: p = {p} | q = {q} | n = {n} | phi = {phi}")
        
        if self.options is None:
            valid = [
                value for value in range(2, min(phi, 31))
                if math.gcd(value, phi) == 1
            ]

            invalid = [
                value for value in range(2, min(phi, 31))
                if math.gcd(value, phi) != 1
            ]

            options = random.sample(valid, min(3, len(valid)))
            options += random.sample(invalid, min(2, len(invalid)))

            random.shuffle(options)

            self.options = options

        self.show_options()

    def show_options(self):
        for widget in self.options_frame.winfo_children():
            widget.destroy()

        for index, value in enumerate(self.options):
            selected = self.data["e"] == value

            button = ctk.CTkButton(
                self.options_frame,
                text=str(value),
                width=95,
                height=45,
                font=theme.font(16, True),
                fg_color=selected and theme.ACCENT or theme.PANEL,
                hover_color=theme.SELECTED,
                border_width=1,
                border_color=theme.ACCENT_DIM,
                text_color=selected and theme.PANEL or theme.TEXT,
                corner_radius=3,
                command=lambda v=value: self.select_exponent(v)
            )
            button.grid(
                row=index // 3,
                column=index % 3,
                padx=7,
                pady=7
            )

        e = self.data["e"]
        phi = self.data["phi"]
        if e is None:
            self.feedback.configure(text="No exponent selected.")
        elif isValidExponent(e, phi):
            self.feedback.configure(
                text=f"VALID! gcd({e}, {self.data['phi']}) = 1",
                text_color=theme.ACCENT
            )
        else:
            self.feedback.configure(
                text="INVALID EXPONENT",
                text_color=theme.DANGER
            )

    def select_exponent(self, value):
        self.data["e"] = value
        self.show_options()
        self.changed()

    def can_continue(self):
        e = self.data.get("e")
        phi = self.data.get("phi")
        return (
            e is not None
            and phi is not None
            and 1 < e < phi
            and math.gcd(e, phi) == 1
        )

# STEP 4

class PrivateExponentStep(Step):
    title = "PRIVATE EXPONENT"
    description = "Calculate the modular multiplicative inverse using the Extended Euclidean Algorithm."

    def build(self):
        self.values_label = ctk.CTkLabel(
            self,
            text="",
            font=theme.font(12, True),
            text_color=theme.ACCENT,
            anchor="w"
        )
        self.values_label.pack(fill="x")
        self.result = ctk.CTkLabel(
            self,
            text="",
            font=theme.font(13),
            text_color=theme.TEXT,
            anchor="w",
            justify="left"
        )
        self.result.pack(fill="x", pady=10)

    def on_show(self):
        e = self.data["e"]
        phi = self.data["phi"]
        p = self.data["p"]
        q = self.data["q"]
        n = self.data["n"]
        self.values_label.configure(text=f"VALUES: p = {p} | q = {q} | n = {n} | phi = {phi} | e = {e}")
        
        d, gcd_value, calculations, substitutions = extendedEuclidSteps(e, phi)
        self.data["d"] = d

        self.result.configure(
            text=(
                f"Find d where:\n"
                f"(e x d) mod phi(n) = 1\n"
                f"({e} x d) mod {phi} = 1\n\n"
                
                f"Euclidean Division:\n"
                f"{chr(10).join(calculations)}\n"
                f"GCD = {gcd_value}\n\n"

                f"Substitutions:\n"
                f"{chr(10).join(substitutions)}\n\n"
                                
                f"Private Exponent, d = {d}\n"
                f"Verification: ({e} x {d}) mod {phi} = {(e * d) % phi}"
            )
        )

    def can_continue(self):
        return self.data.get("d") is not None

# STEP 5

class ResultsStep(Step):
    title = "RSA KEY GENERATED"
    description = "Your RSA public and private keys have been generated."

    def build(self):
        self.result = ctk.CTkLabel(
            self,
            text="",
            font=theme.font(15, True),
            text_color=theme.ACCENT,
            anchor="w",
            justify="left"
        )
        self.result.pack(fill="x", pady=20)

    def on_show(self):
        n = self.data["n"]
        e = self.data["e"]
        d = self.data["d"]

        self.result.configure(
            text=(
                "PUBLIC KEY\n"
                f"(n, e) = ({n}, {e})\n\n"
                "PRIVATE KEY\n"
                f"(n, d) = ({n}, {d})\n\n"
                "RSA KEY PAIR GENERATED SUCCESSFULLY."
            )
        )

    def can_continue(self):
        return (
            self.data.get("n") is not None
            and self.data.get("e") is not None
            and self.data.get("d") is not None
        )

class Stage1Page(StagePage):
    stage_number = 1
    title = "RSA KEY GENERATION"
    description = "Generate Public and Private Key"
    steps = [
        IdentifyPrimeNumStep,
        ParametersStep,
        PublicExponentStep,
        PrivateExponentStep,
        ResultsStep
    ]
