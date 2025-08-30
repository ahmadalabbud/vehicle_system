from engine import Engine
from truck import Truck

#definition the engine and the truck
truck_engine = Engine(400)
my_truck = Truck("mercedes",truck_engine)

#test the system
print(my_truck.start_engine())
print(my_truck.load_weight(800))
print(my_truck.drive("right"))
print(my_truck.get_cargo_status())
print(my_truck.stop_engine())