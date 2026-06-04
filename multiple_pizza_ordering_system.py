def calculate_single_pizza_cost(pizza_number):
    print(f"\nPizza {pizza_number}")
    print("Choose pizza size:")
    print("1. small = $10")
    print("2. medium = $15")
    print("3. large = $20")

    size_choice = input("enter the size of pizza: ").strip().lower()
    if size_choice == "1" or size_choice == "small":
        cost = 10
        print("Selected small pizza.")
    elif size_choice == "2" or size_choice == "medium":
        cost = 15
        print("Selected medium pizza.")
    elif size_choice == "3" or size_choice == "large":
        cost = 20
        print("Selected large pizza.")
    else:
        print("Invalid size.")
        return None

    try:
        num_toppings = int(input("enter the number of toppings: ").strip())
    except ValueError:
        print("Invalid number of toppings.")
        return None

    print("Choose toppings:")
    print("1. Cheese = $2")
    print("2. Pepperoni = $3")
    print("3. Olives = $5")
    print("4. Jalapenos = $5")

    for _ in range(num_toppings):
        topping_choice = input("enter your tooping: ").strip().lower()
        if topping_choice == "1" or topping_choice == "cheese":
            cost += 2
            print("Added cheese.")
        elif topping_choice == "2" or topping_choice == "pepperoni":
            cost += 3
            print("Added pepperoni.")
        elif topping_choice == "3" or topping_choice == "olives":
            cost += 5
            print("Added olives.")
        elif topping_choice == "4" or topping_choice == "jalapenos":
            cost += 5
            print("Added jalapenos.")
        else:
            print(f"Unknown topping '{topping_choice}', ignoring.")

    print(f"Pizza {pizza_number} cost: ${cost}")
    return cost


def calculate_order_cost():
    try:
        num_pizzas = int(input("enter the number of pizzas: ").strip())
    except ValueError:
        print("Invalid number of pizzas.")
        return

    if num_pizzas <= 0:
        print("Number of pizzas must be at least 1.")
        return

    order_value = 0
    for pizza_number in range(1, num_pizzas + 1):
        pizza_cost = calculate_single_pizza_cost(pizza_number)
        if pizza_cost is None:
            print("Order cancelled.")
            return
        order_value += pizza_cost

    delivery_charge = 0 if order_value >= 50 else 5
    total_cost = order_value + delivery_charge

    print("\nOrder summary")
    print(f"Order value: ${order_value}")
    print(f"Delivery charge: ${delivery_charge}")
    print(f"Total cost: ${total_cost}")

if __name__ == "__main__":
    calculate_order_cost()
