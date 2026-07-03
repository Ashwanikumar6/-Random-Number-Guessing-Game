import random
num = random.randint(1,101)
tries = 0
print("🎮 Welcome to Number Guessing Game!")

while tries <= 10:
    guess = int(input("enter your guess between 1 to 100 : "))
    if num==guess:
        print(f"🎉 Congratulations! You guessed the number in {tries} tries.")
        tries += 1
        break

    elif num < guess:
        print(" 📉 No is little bit lower")
        tries += 1

    elif num > guess:
        print(" 📈 No is little bit greater")
        tries += 1

    else:
        print("You guessed it wrong ")
        tries += 1
if tries == 10 and guess != num:
    print("❌ You have taken all your tries!")
    print(f"The correct number was {num}")

print("Thanks for playing this game press f5 to replay")  
    