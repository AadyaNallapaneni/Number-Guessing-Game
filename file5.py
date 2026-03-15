import random

numbers = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,33,24,25,26,27,28,29,30]

secret_number = random.choice(numbers)

guess_list = []

print("Number Guessing Game")

guess = int(input("Guess a number between 1 and 30: "))

while guess != secret_number:

    guess_list.append(guess)

    if guess < secret_number:
        print("Too low")
    else:
        print("Too high")

    guess = int(input("Try again: "))

guess_list.append(guess)

print("You guessed the number!")
print("Your guesses were:", guess_list)
print("Total guesses:", len(guess_list))