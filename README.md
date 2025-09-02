# VENDING MACHINE (Python CLI Project)

## A functional simple project fully written in Python

A simple Python program that simulates a coffee vending machine.
Created as part of my **100 Days of Python** learning journey.

This program is created as a beginner-friendly learning exercise focused on Python fundamentals like loops, conditionals, and input handling.

Let's get started!

### 🎯 Game Objective
To simulate the working of a coffee vending machine:
* Accept user input for drinks.
* Check machine resources.
* Process money transactions.
* Dispense drinks if requirements are met.

## How it works
* At the start, the machine is preloaded with resources by default value (water, milk, coffee).  
* The program continuously prompts the user until they type **"off"** to stop.  
* The program can accept three types of input:
    1. **Drink name** -> Order a drink (espresso/latte/cappuccino).  
        - Machine checks if enough resources are available.  
        - If yes, the program asks for money input.  
        - If payment is sufficient, the drink is made and resources are deducted.  
        - If not, money is refunded.  
    2. **"report"** -> Displays current resources (water, milk, coffee, and money).  
    3. **"off"** -> Turns off the machine (program ends).  


## Concept:
* **`while` loops** -> keep the program running until turned off.  
* **Conditionals (`if/elif/else`)** -> handle user choices and logic checks.  
* **Functions** -> break down tasks:  
  - `is_resources_enough()` -> check resources is sufficient to make the drink
  - `process_money()` -> return total money inserted.  
  - `transaction_pass()` -> validate if payment is sufficient, return balance if any.  
  - `make_coffee()` -> deduct resources and “serve” the drink.  

## It has the following features:
* Order different drinks (espresso, latte, cappuccino).  
* Resource management (deduct ingredients after each drink).   
* “Report” option to check remaining resources.  
* “Off” command to stop the machine.  

## Weakness/To improve:
* Add input validation (e.g., reject invalid drink names).  
* Allow refilling resources (water, milk, coffee).  
* To support more drink types.  


## Versioning
* 1.0: Initial release: basic coffee machine simulation