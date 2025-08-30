class Engine:
    def __init__(self, horsepower):
        self.horspower = horsepower

    def start(self):
        return f"The engine start with power {self.horspower}"
    
    def stop(self):
        return f"The engine stopt"
