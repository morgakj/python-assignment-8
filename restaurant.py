"""
TASK: Create a RestaurantOrder class.

Requirements:
1. Store orders in a dictionary (item → quantity).
2. Provide a method to add items to the order.
3. Provide a method to remove items from the order.
4. Provide a method to calculate the total bill (use a price list dictionary).
5. Provide a method to show the current order.

Example Usage:
    prices = {"Pizza": 2000, "Burger": 1500, "Drink": 500}
    order = RestaurantOrder(prices)
    order.add_item("Pizza", 2)
    order.add_item("Drink", 3)
    print(order.calculate_total())  # 5500
"""
class RestaurantOrder:
    def __init__(self, prices):
        self.orders = {}   
        self.prices = prices   

    def add_item(self, item_name, quantity):
        if item_name in self.prices:  
            if item_name in self.orders:
                self.orders[item_name] += quantity
            else:
                self.orders[item_name] = quantity
        else:
            return f"{item_name} is not available in the menu."

    def remove_item(self, item_name, quantity):
        if item_name in self.orders:
            if self.orders[item_name] >= quantity:
                self.orders[item_name] -= quantity
                if self.orders[item_name] == 0:
                    del self.orders[item_name]
            else:
                return f"Not enough {item_name} in the order."
        else:
            return f"{item_name} not found in the order."

    def calculate_total(self):
        return sum(self.orders[item] * self.prices[item] for item in self.orders)

    def show_current_order(self):
        return self.orders



prices = {"Pizza": 2000, "Burger": 1500, "Drink": 500}
order = RestaurantOrder(prices)
order.add_item("Pizza", 2)
order.add_item("Drink", 3)
print(order.show_current_order())  
print(order.calculate_total())      
