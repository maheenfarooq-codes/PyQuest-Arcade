import random
import json
import os
SAVE_FILE= "player_data.json"
# ====================== 1. CLASSES AND OBJECTS ==================
class Player :
    def __init__(self,name):
        self.name = name
        self.score=0
        self.inventory=[]
    def add_score(self,points):
        self.score+= points
        print(f"{self.name} gained {points} points! Total: {self.score}")
    def add_item(self,item):
        self.inventory.append(item)
        print(f"Added {item} to inventory")
    def show_status(self):
        print(f"\n---{self.name}'s Status ---")
        print(f"Score:{self.score}")
        print(f"Inventory:{self.inventory if self.inventory else'Empty'}")
        print("------------------\n")
# ==================== 2. CALCULATOR MODULE =====================
def calculator():
    """Functions + Loops + Error Handling"""
    print("\n--- Calculator Mode ---")
    while True: #LOOP
        try:
            num1= float(input("Enter first number:"))
            op = input("Enter operator +,-,*,/ or 'q' to quit:")
            if op == 'q':
                break
            num2 = float(input("Enter second number:"))

             #Functions inside if/else
            if op == '+':
                result = add(num1,num2)
            elif op == '-':
                result = subtract(num1,num2)
            elif op == '*':
                result = multiply(num1,num2)
            elif op == '/':
                result = divide(num1,num2)
            else:
                print("Invalid operator")
                continue
            print(f"Result:{result}")
        except ValueError:
            print("Please enter valid numbers")
        except ZeroDivisionError:
            print("Can't divide by zero ")
def add(a,b): return a+b        #Function
def subtract(a,b): return a-b
def multiply(a,b): return a*b
def divide(a,b): return a/b
#====================3. GUESSING GAME MODULE================
def guessing_game(player):
    """Loops + Conditions + Random + Using Objects"""
    print(f"\n--- Guessing Game for {player.name} ---")
    secret_number = random.randint(1,20)
    attempts = 0
    max_attempts = 5
    while attempts<max_attempts:     #LOOP
        try:
            guess = int(input(f"Guess 1-20. Attempt {attempts+1}/{max_attempts}:"))
            attempts += 1

            if guess == secret_number:
                points = (max_attempts - attempts + 1)*10
                print("Correct!")
                player.add_score(points)
                player.add_item("Golden Key")
                return
            elif guess < secret_number:
                print("Too Low!")
            else:
                print("Too high!")
        except ValueError:
            print("Enter a number please")
    print(f"Game Over! The number was {secret_number}")
# ======================= 4.File Handling ========================
def save_player(player):
    data = {"name":player.name, "score":player.score,"inventory": player.inventory}
    with open(SAVE_FILE, "w") as f:  #FILE I/O
        json.dump(data,f)
    print("Game saved!")

def load_player():
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE,"r") as f:
            data = json.load(f)
        player = Player(data["name"])
        player.score = data["score"]
        player.inventory = data["inventory"]
        print(f"Welcome back {player.name}!")
        return player
    else:
        name = input("Enter your name:")
        return Player(name)
# ====================== 5. MAIN MENU + LOOPS =====================
def main():
    print("===== PYTHON PRACTICE ARCADE =====")
    player = load_player()

    while True: # MAIN LOOP
        print("\n1. Calculator")
        print("\n2.Guessing Game")
        print("\n3.Show Status")
        print("\n4.Save & Quit")

        choice = input("Choose:")
        if choice == '1':
            calculator()
        if choice == '2':
            guessing_game(player)
        if choice == '3':
            player.show_status()
        if choice == '4':
            save_player(player)
            print("Bye!")
            break
        else:
            print("Invalid choice")
if __name__== "__main__":
    main()
        
    

                        
