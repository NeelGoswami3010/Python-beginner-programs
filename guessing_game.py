#My first python code to make a Guessing Game 
import random
random.randint
jackpot = random.randint(1,100)             

guess = int(input("Guess a random number from 1-100: "))  
counter = 1

while guess != jackpot:
    if guess < jackpot:
        print("Guess Higher")
    else:
        print("Guess Lower")

    guess = int(input("Guess a random number from 1-100: "))  
    counter += 1
print("Correct guess, 7 crore!!!!")
print("You took: ", counter, "attempts")    
                