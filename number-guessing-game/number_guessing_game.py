import random
import json
from pathlib import Path
def game():
    while(1):
        difficulty_chances = {
            "Easy" : 10,
            "Medium" : 5,
            "Hard" : 3,
        }
        print("Welcome to the game")
        print("I am thinking of a number between 1 and 100")
        print("Difficulty levels")
        print("1.Easy (10 chances)")
        print("2. Medium (5 chances)")
        print("3. Hard (3 chances)")
        print("4. Quit")
        choice = int(input("Please choose a difficulty level(1,2,3):"))

        if choice == 4:
            return
        if choice not in range(1,len(difficulty_chances)+1):
            print("Please enter a valid difficulty level")
            return


        keys = list(difficulty_chances.keys())
        left_chances = None
        selected_difficulty = None
        for i, difficulty in enumerate(difficulty_chances):
            if i+1 == choice:
                left_chances = difficulty_chances[keys[i]]
                selected_difficulty = difficulty


        print("Great! let us start the game")
        number = int(random.randint(1,10))
        guess = None
        for i in range(1,left_chances+1,1):
            guess = int(input("Guess the number"))
            if (guess < number):
                print(f"Incorrect! The number is greater than {guess}")
            elif guess == number:
                
                print(f"Congrats you have guesssed the correct number in {i} attempts ")
                saved_scores = None
                try:
                    with open("top_score.json", "r") as f:
                        saved_scores = json.load(f)
                        print(saved_scores)

                except (FileNotFoundError, json.JSONDecodeError):
                    saved_scores = {}

                saved_scores[selected_difficulty] = i

                with open("top_score.json", "w") as f:
                    print(saved_scores)
                    json.dump(saved_scores, f, indent=4)

                print("Score saved successfully!")
                return
            else:
                print(f"Incorrect! The number is less than {guess}")
        print("You have run out of chances")
        


if __name__ == "__main__":
	game()
