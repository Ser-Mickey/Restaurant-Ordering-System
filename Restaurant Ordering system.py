# A restaurant Ordering system

class   Restaurant:
    def __init__(self):
        self.menu = {
            "Burger": 5000,
            "Pizza": 8000,
            "Pasta": 3000
        }
        self.orders = []
        
    def show_menu(self):
        print("\n______Menu_______:")
        for item, price in self.menu.items():
            print(f"{item}: {price}")
            
    def order(self, item):
        if item in self.menu:
            self.orders.append(item)
            print(f"{item} has been added to your order.")
        else:
            print(f"Sorry, {item} not available on the menu.")
            
    def bill(self):
        total = 0
        
        print("\n_____Your Order_______")
        for item in self.orders:
            print(item, "_", self.menu[item])
            total += self.menu[item]
        print(f"Total: {total}")
        
        
r = Restaurant()
while True:
    r.show_menu()
    
    food = input("Enter the food item you want to order (or type 'done' to finish): ")
    r.order(food)
    
    more = input("Do you want to order more? (yes/no): ")
    if more.lower() != 'yes':
        break
    
    r.bill()