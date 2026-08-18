#Define the menu of the restaurant
menu={
    "Pizza":149,
    "French_Fries":89,
    "Pasta": 99,
    "Salad":49,
    "Maggie":29,
    "Burger":70,
    "Coffee":20,
    "Juice":20,
    "Momos":60
    }
#Greet
print("==========Welcome to Vaish Restaurant==========")
print("Pizza: Rs149\nFrench Fries: Rs89\nPasta: Rs99\nSalad: Rs49\nMaggie: Rs29\nBurger: Rs70\nCoffee: Rs20\nJuice: Rs20\nMomos: Rs60")

order_total=0

item_1=input("Enter the name of the item you want to order=")
if item_1 in menu:
    order_total+=menu[item_1]
    print(f"Your item {item_1} has been added to your order")
else:
    print(f"Ordered item {item_1} is not available yet!")

while True:
    another_order=input("Do you want to add another item? (Yes/No)\n")
    if another_order=="Yes":
        item_2=input("Enter the name of the item you want to order=")
        if item_2 in menu:
            order_total+=menu[item_2]
            print(f"Your item {item_2} has been added to your order")
        else:
            print(f"Ordered item {item_2} is not available yet!")
    elif another_order=="No":
        break

print(f"Total amount to pay is:{order_total}")