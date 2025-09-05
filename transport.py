"""
TASK: Create a Bus class.

Requirements:
1. Store bus capacity and passenger list.
2. Provide a method to add a passenger (if space available).
3. Provide a method to remove a passenger.
4. Provide a method to show all passengers.

Example Usage:
    metro_bus = Bus(capacity=3)
    metro_bus.add_passenger("John")
    metro_bus.add_passenger("Mary")
    metro_bus.add_passenger("Paul")
    metro_bus.add_passenger("Lisa")  # "Bus is full!"
    print(bus.show_passengers())  # ["John", "Mary", "Paul"]
"""
class Bus:
    def __init__(self,name,capacity):
        self.capacity =capacity
        self.name =name
        
        self.passenger_list =[]
    def add_passenger(self, name, capacity=3):
        if self.passenger_list >=capacity:
            return f"{name} Bus is full!"
        else:

            self.passenger_list.append(name)
            return f"{name} added suceefully"
    def remove_passenger(self, name):
        if name in self.passenger_list:
            self.passenger_list.remove(name)
            return f"{name}remove"
        else:
            return f"{name} not found"
    def show_passengers_list(self, name):
        return self.passenger_list
metro_bus = Bus(capacity=3)
metro_bus.add_passenger("John")
metro_bus.add_passenger("Mary")
metro_bus.add_passenger("justice")
metro_bus.add_passenger("Lisa")  # "Bus is full!"
print(bus.show_passengers())  # ["John", "Mary", "Paul"]



