import random

target = random.randint(1, 100)

while True:
    userChoice = int(input("Guess the number : "))
    if userChoice == target:
        print("Congratulation you guess the right one")
        break
    elif userChoice < target:
        print("Your number was too small guess the big one")
    else:
        print("Your number was too big guess the small one")


print("------Game Over------")
