
class GameState:
    def __init__(self, root, difficulty="EASY", time_limit=300):
        self.root = root

        self.difficulty = difficulty
        self.score = 100
        self.time_left = time_limit

        self.time_expired = False
        self.timer_running = False
        self.timer_job = None

        # Components that want to receive state updates
        self.listeners = []

    # Register a component to receive updates
    def subscribe(self, callback):
        if callback not in self.listeners:
            self.listeners.append(callback)

    def unsubscribe(self, callback):
        if callback in self.listeners:
            self.listeners.remove(callback)

    # Notify all registered components
    def notify(self):
        for callback in self.listeners[:]:
            callback()

    # Score management
    def add_score(self, points):
        self.score = max(0, self.score + points)
        self.notify()

    # Timer management
    def start_timer(self):
        if self.timer_running or self.time_expired:
            return

        self.timer_running = True
        self.timer_job = self.root.after(1000, self.update_timer)

    def update_timer(self):
        self.timer_job = None

        if not self.timer_running:
            return

        self.time_left -= 1

        if self.time_left <= 0:
            self.time_left = 0
            self.time_expired = True
            self.timer_running = False

        self.notify()

        if self.timer_running:
            self.timer_job = self.root.after(1000, self.update_timer)

    def stop_timer(self):
        self.timer_running = False

        if self.timer_job is not None:
            self.root.after_cancel(self.timer_job)
            self.timer_job = None

