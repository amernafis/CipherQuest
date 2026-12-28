import customtkinter as ctk

WINDOW_WIDTH = 1100
WINDOW_HEIGHT = 700

BG = "#0a140d"
PANEL = "#050d08"
SELECTED = "#1d2b1f"

ACCENT = "#00ff6a"
ACCENT_DIM = "#1b6b3a"
ACCENT_HOVER = "#00cc55"

TEXT = "#e8f5e9"
MUTED = "#9db3a2"
DANGER = "#ff5c5c"

FONT_FAMILY = "Consolas"


def font(size, bold=False):
    return ctk.CTkFont(family=FONT_FAMILY, size=size, weight="bold" if bold else "normal")