#CONCESSION STAND PRPOGRAM

menu = {"pizza" : 3.00 , "nachos" : 4.50 ,"popcorn" : 6.00 ,"fries" : 2.50 , "soda" : 3.00}

cart = []
total = 0

print("------------Menu-------------")

for key , value in menu.items():
    print(f"{key} : {value}")

print("------------Menu-------------")

while True:
    food = input("Select an item (q to Quit) : ").lower()

    if food == "q":
        break
    elif menu.get(food) is not None:
        cart.append(food)

        for food in cart:
            total += menu.get(food)

            print(food , end=" ")

        print()
        print(f"Your Total is : ${(total):.2f}")

print("----------THANKS FOR COMING----------")