from vehicle import Vehicle
from engine import Engine

class Truck(Vehicle):
    def __init__(self, brand, engine):
        super().__init__(brand, engine)
        self.__cargo_weight = 0

    def start_engine(self):
        return f"{self.brand}: {self.engine.start()}"
    
    def stop_engine(self):
        return f"{self.brand}: {self.engine.stop()}"
    
    def drive(self, direction):
        direction = direction.lower()
        if direction == "right":
            return f"{self.brand} drives right"
        elif direction == "left":
            return f"{self.brand} drives left"
        else :
            return f"{self.brand} drives direct"
        
    def load_weight(self, weight):
        self.__cargo_weight += weight
        return f"{self.brand} loaded {weight}kg, the curently weight is {self.__cargo_weight}kg"
    
    def get_cargo_status(self):
        return f"{self.brand} has the curently weight {self.__cargo_weight}kg"