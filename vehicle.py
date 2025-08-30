from abc import ABC, abstractmethod

class Vehicle(ABC):
    def __init__(self, brand, engine):
        self.brand = brand
        self.engine = engine

    @abstractmethod
    def start_engine(self):
        pass

    @abstractmethod
    def stop_engine(self):
        pass

    @abstractmethod
    def drive(self, direction):
        pass