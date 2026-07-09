class Coffee:

    # Initialize coffee(name and price)

    def __init__(self,name,price):

        self.name=name
        self.price=price

class Order:

    # Initialise order

    def __init__(self):

        self.items=[]

    # Add Item to Order

    def add_item(self,coffee):

        self.items.append(coffee)
        print(f"Added {coffee.name} to your order")

    # Calculate Total Price

    def total(self):
        return sum(item.price for item in self.items)
    
    # Show Order Summary

    def show_order(self):
        if not self.items:
            print("No items ordered yet")
            return 
        print("\n Your Orders")
        for i,item in enumerate(self.items,1):
            print(f"{i}. {item.name} - INR{item.price}")
            print(f"Total : INR{self.total()}\n")

    # Checkout

    def checkout(self):
        if not self.items:
            print("Your cart is empty")
            return
        self.show_order()
        check=input("Proceed to Checkout? (Yes/No): ").strip().lower()
        if check=="y" or "yes":
            print("Order Confirmed, Thank You")
            self.items.clear()
        else:
            print("Order Cancelled")

# Display Menu

def main():
    menu=[

        Coffee("Americano", 350),
            
        Coffee("Cappuccino", 550),

        Coffee("Espresso", 420),

        Coffee("Latte", 500)

        ]
    order=Order()

    # User Interaction

    while True:
        print("\n --- COFFEE MENU ---")
        for i,coffee in enumerate(menu,1):
            print(f"{i}. {coffee.name} - INR{coffee.price}")
        print("5. View Order")
        print("6. Checkout")
        print("7. Exit")
        choice=input("Choose an option: ")
        if choice in ["1","2","3","4"]:
            order.add_item(menu[int(choice)-1])
        elif choice=="5":
            order.show_order()
        elif choice=="6":
            order.checkout()
        elif choice=="7":
            print("Thanks for Visiting")
            break
        else:
            print("Invalid Choice")

if __name__=="__main__":
    main()