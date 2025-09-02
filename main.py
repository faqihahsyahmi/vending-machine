from drink_data import MENU
from resource_data import resources
from art import art

bank = 0 #machine initial money
machineOn = True

def is_resources_enough(drink_ingredients): #takes the ingredients of the drink user chose as the input
    """To check whether resources sufficient to make the drink"""
    #resource_ = MENU[drink]["resources"]
    for item in drink_ingredients:
        if drink_ingredients[item] > resources[item]:
            print(f"Sorry, not enough {item}") #item that is currently being loping thru
            return False #not enough resources
    return True

def process_money(): #no input will be pass in to this func but will return the total money processed
    """To return the total amount of money user input."""
    total = int(input("Insert money: RM"))
    return total

def transaction_pass(payment, cost):
    """Takes payment inserted by user and the drink cost as input.
    Returns True if payment success, False if money not enough."""
    if payment > drink["cost"]:
        #add money to machine's balance
        global bank
        bank += drink["cost"]
        #check change
        change = round(payment - drink["cost"],2)
        print(f"Here's your drink. Change RM{change}.")
        return True
    else:
        print(f"Not enough money. Refunded RM{payment}.")
        return False

def make_coffee(drink_ingredients, user_choice): #will take drink ingredients as input then deduct the resources
    """Deduct from resources based on the ingredients user's chose."""
    for item in drink_ingredients:
        resources[item] -= drink_ingredients[item]
    print(f"Enjoy your {user_choice}!")
    return True

print(art)
while machineOn:
    user_choice = input("What would you like? Cappuccino/Espresso/Latte: ").lower()
    
    if user_choice == "off":
        machineOn = False
    elif user_choice == "report":
        print(f"Water: {resources["water"]}ml")   
        print(f"Milk: {resources["milk"]}ml")         
        print(f"Coffee: {resources["coffee"]}g")
        print(f"Money: RM{bank}")
    else:
        drink = MENU[user_choice]
        #print(drink)
        #func to check if resource enough
        if is_resources_enough(drink["ingredients"]):
            #to process money
            payment = process_money() #the money user input will be return here
            #func to check transaction success or not
            if transaction_pass(payment, drink["cost"]):
                #func to make coffee - deduct the resource form machine
                make_coffee(drink["ingredients"], user_choice)
                #print("Your drink") #test
