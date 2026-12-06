
import random

print("================================")
print("     NUMBER GUESSING GAME")
print("================================")

secret_number = random.randint(1, 10)

print("I have selected a number between 1 and 10.")

guess = int(input("Enter your guess: "))

if guess == secret_number:
    print("Congratulations!")
    print("You guessed the correct number.")

else:
    print("Sorry! Wrong guess.")
    print("The correct number was:", secret_number)

print("Thank you for playing!")
