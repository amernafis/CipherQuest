STAGE_TIME = {
    "Easy": 500, 
    "Medium": 240, 
    "Hard": 180
}
PRIME_RANGES = {
    "EASY": (10, 30),
    "MEDIUM": (20, 60),
    "HARD": (40, 100)
}

class GameState:
    def __init__(self, root, name, difficulty):
        self.root = root

        self.name = name
        self.difficulty = difficulty
        self.score = 100

        self.time_left = STAGE_TIME.get(difficulty, 300)
        self.time_expired = False
        self.timer_running = False
        
        self._timer_job = None
        self._listeners = []

    def connect(self, callback):
        if callback not in self._listeners:
            self._listeners.append(callback)

    def disconnect(self, callback):
        if callback in self._listeners:
            self._listeners.remove(callback)

    def _notify(self):
        for callback in self._listeners[:]:
            callback()

    def add_score(self, points):
        self.score = max(0, self.score + points)
        self._notify()

    def start_timer(self):
        if self.timer_running or self.time_expired:
            return

        self.timer_running = True
        self._timer_job = self.root.after(1000, self.update_timer)

    def update_timer(self):
        self._timer_job = None

        if not self.timer_running:
            return

        self.time_left -= 1

        if self.time_left <= 0:
            self.time_left = 0
            self.time_expired = True
            self.timer_running = False

        self._notify()

        if self.timer_running:
            self._timer_job = self.root.after(1000, self.update_timer)

    def stop_timer(self):
        self.timer_running = False

        if self._timer_job is not None:
            self.root.after_cancel(self._timer_job)
            self._timer_job = None

