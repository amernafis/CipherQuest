import customtkinter as ctk

from components.game_state import GameState
from game.game_over import GameOverPage
import theme
from game.page_1 import Stage1Page
from game.welcome import WelcomePage

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("SPY TERMINAL")
        self.geometry(f"{theme.WINDOW_WIDTH}x{theme.WINDOW_HEIGHT}")
        self.configure(fg_color=theme.BG)

        self.page = None

        self.show_page(WelcomePage(self, on_start=self.start_game))

    def show_page(self, page):
        if self.page is not None:
            self.page.destroy()

        self.page = page
        self.page.pack(fill="both", expand=True)

    def start_game(self, name, level):
        print(f"Starting game with name: {name} and level: {level}")

        self.game_state = GameState(
            self,
            name=name,
            difficulty=level,
        )
        self.game_state.start_timer()

        self.show_page(Stage1Page(
            self, 
            self.game_state, 
            self.page1_completed,
            self.game_over,
        ))

    def page1_completed(self, data):
        print("Page 1 Completed!")

    def game_over(self):
        self.show_page(
            GameOverPage(
                self,
                self.game_state,
                on_restart=self.restart
            )
        )

    def restart(self):
        self.game_state.stop_timer()
        self.game_state = None
        self.show_page(WelcomePage(self, on_start=self.start_game))

app = App()
app.mainloop()