import customtkinter as ctk

from components.game_state import GameState
import components.theme as theme
from game.page_1 import Stage1Page
from game.welcome import WelcomePage

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("SPY TERMINAL")
        self.geometry(f"{theme.WINDOW_WIDTH}x{theme.WINDOW_HEIGHT}")
        self.configure(fg_color=theme.BG)

        self.mission_state = None
        self.current_stage = None

        self.welcome_page = WelcomePage(self, on_start=self.start_game)
        self.welcome_page.pack(fill="both", expand=True)

    def start_game(self, name, level):
        print(f"Starting game with name: {name} and level: {level}")
        self.welcome_page.pack_forget()

        self.game_state = GameState(
            self,
            difficulty=level,
            time_limit=300
        )
        self.game_state.start_timer()

        self.stage_1_page = Stage1Page(self, self.game_state)
        self.stage_1_page.pack(fill="both", expand=True)

app = App()
app.mainloop()