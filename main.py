import time
import random

def playerInput():
    gameContinue = True
    print("1. Open Inventory")
    print("2. Open Map")
    print("3. Check Stats")
    print("4. Quit")
    choice = input("Choose an option > ")

    if choice == "1":
        print("You've opened your inventory")
        playerInput()
    elif choice == "2":
        print("You've opened your map")
        playerInput()
    elif choice == "3":
        print("You've checked your stats")
        playerInput()
    elif choice == "4":
        print("Goodbye")    
    else:
        print("Select a valid option")
        playerInput()

def gameLoop():
    while True:
        #render()
        playerInput()
        break
gameLoop()
