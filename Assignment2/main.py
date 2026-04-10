import data
from sandwich_maker import SandwichMaker
from cashier import Cashier
from sandwich_maker import SandwichMaker
from cashier import Cashier

# Make an instance of other classes here
resources = data.resources
recipes = data.recipes
sandwich_maker_instance = SandwichMaker(resources)
cashier_instance = Cashier()




def main():
    ###  write the rest of the codes ###
    running = True

    while running:
        choice = input("What would you like? (ham_sandwich/off): ")

        if choice == "off":
            running = False

        elif choice in recipes:
            sandwich = recipes[choice]
            ingredients = sandwich["ingredients"]
            cost = sandwich["cost"]

            if sandwich_maker_instance.check_resources(ingredients):

                money = cashier_instance.process_coins()

                if cashier_instance.transaction_result(money, cost):
                    sandwich_maker_instance.make_sandwich(choice, ingredients)

        else:
            print("Invalid choice.")


if __name__=="__main__":
    main()
