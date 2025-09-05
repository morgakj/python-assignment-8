"""
TASK: Create an Inventory class.

Requirements:
1. Store items in a dictionary (item_name → quantity).
2. Provide a method to add items (with quantity).
3. Provide a method to remove items (only if available).
4. Provide a method to update stock levels.
5. Provide a method to display all inventory items.

Example Usage:
    treasure_store = Inventory()
    favour_store = Inventory()

    treasure_store.add_item("Apples", 50)
    treasure_store.add_item("Bananas", 30)
    treasure_store.remove_item("Apples", 10)
    print(treasure_store.show_inventory())  # {"Apples": 40, "Bananas": 30}

    favour_store.add_item("Milk", 50)
    favour_store.add_item("Garri", 30)
    favour_store.remove_item("Milk", 40)
    print(treasure_store.show_inventory())  # {"Milk": 10, "Garri": 30}
"""
class Inventory:
    def __init__(self):
        self.items ={}
    def add_item(self, item_name, quantity):
        if item_name in self.items:
            self.items[item_name] += quantity
            return self.items
        else:
            self.items[item_name] = quantity

    def remove_item(self, item_name,quantity):
        if item_name in self.items:
            if self.items[item_name] >= quantity:
               self.items[item_name] -=quantity
               if self.items[item_name] ==0:
                   self.items.pop(item_name)
            else:
                return f"not enough(item_name) in the stock"
                
            
        else:
            return f"{item_name} not found in the inventory"
    
    def update_item(self, item_name, new_quantity):
        if new_quantity <= 0:
            if item_name in self.items:
                del self.items[item_name]  
        else:
            self.items[item_name] = new_quantity

    def show_inventory(self):
        return self.items
treasure_store = Inventory()
favour_store = Inventory()

treasure_store.add_item("Apples", 50)
treasure_store.add_item("Bananas", 30)
treasure_store.remove_item("Apples",10)
print(treasure_store.show_inventory())  

favour_store.add_item("Milk", 50)
favour_store.add_item("Garri", 30)
favour_store.remove_item("Milk", 40)
print(favour_store.show_inventory())    


        
    
    
