import random
numbers = range(1, 101)
number = random.choice(list(numbers))
while (guess := int(input("Guess the number: "))) != number:
    if guess > number:
        print("Too high")
    else:
        print("Too low")
print("Correct! You guessed it")