import random
num = random.randint(1 , 100)

attempt = 0
while True:
    user_guess = int(input("Enter Guess :"))
    attempt += 1
    
    if user_guess < num:
        print("Too Low... Try again !!")
    elif user_guess > num:
        print("Too High... Try again !!")
    else:
        print("Correct Guess....")
        print("Total Attempt :",attempt)
        break