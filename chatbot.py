import random
import time
count = 0

#calculator
def calculator(a, b, operation):
        if operation == "add":
            return a + b
        elif operation == "subtract":
            return a - b
        elif operation == "multiply":
            return a * b
        elif operation == "divide":
            if b != 0:
                return round(a/b,2)
            else:
                return "You cannot divide a number by zero."
        else:
            return -1
        
#mathquiz       
def math_quiz1(timer):
    global count
    num1 = random.randint(1,15)
    num2 = random.randint(1,15)
    start_time = time.time()
    a1 = int(input(f"{num1} x {num2}: "))
    # print(num1 * num2)
    end_time = time.time()
    time_taken = end_time - start_time
    if time_taken > timer:
        print(f"Sorry! Your time is up! You took more than {timer} seconds.")
    else:
        if a1 == num1 * num2:
            count += 1
    return count

#mathquiz
def math_quiz(timer):
    global count
    for i in range(10):
        count = math_quiz1(timer)
    
    if count <= 5:
        print(f"You got {count}/10. Better luck next time!")
    else:
        print(f"You got {count}/10. Execellent work!  \n")
    
#rockpaperscissors
def rps():

    count1 = 0
    for i in range(10):
        user_input = input("Enter your choice(rock, paper, scissors): ").lower()
        choice = random.randint(1,3)
        if choice == 1:
            computer_choice = "rock"
        elif choice == 2:
            computer_choice = "scissors"
        else:
            computer_choice = "paper"

        print(f"The computer chose {computer_choice}. ", end = "")
        if (user_input == "rock" and computer_choice == "scissors") or (user_input == "paper" and computer_choice == "rock") or (user_input == "scissors" and computer_choice == "paper"):
            print("You won!")
            count1 += 1
        elif user_input == computer_choice:
            print("It is a tie.")
        else:
            print("The computer won.")

    if count1 <= 5:
        print(f"You got {count1}/10. Better luck next time! \n")
    else:
        print(f"You got {count1}/10. Execellent work!  \n")

#moodchecker
def mood_checker(name):
    sad_response = ["I hope your day gets better!", "I am here to cheer you up!", "Don't give up!"]
    happy_response = ["Glad to hear it!", "That's awesome!", "Keep smiling!"]
    angry_response = ["Take a minute to relax.", "Eat something that you love!", "Spend time with your family."]
    excited_response = ["Awesome!", "Woohoo!", "Lets go!"]
    hungry_response = ["Mee too!", "Hope you become full soon!", "I can feed you with data!"]

    print("\n--- Mood Checker ---\n")

    while True:
        message = input(f"{name}: ").lower()

        if ("sad" in message) or ("depressed" in message) or ("lonely" in message):
            print(f"SaraGPT: {random.choice(sad_response)}")
        elif ("happy" in message) or ("joyful" in message) or ("cheerful" in message):
            print(f"SaraGPT: {random.choice(happy_response)}")
        elif ("angry" in message) or ("irritated" in message) or ("frustrated" in message):
            print(f"SaraGPT: {random.choice(angry_response)}")
        elif ("excited" in message) or ("eager" in message) or ("glad" in message):
            print(f"SaraGPT: {random.choice(excited_response)}")
        elif ("hungry" in message) or ("starving" in message) or ("peckish" in message):
            print(f"SaraGPT: {random.choice(hungry_response)}")
        elif ("bye" in message) or ("exit" in message) or ("quit" in message):
            print("SaraGPT: Goodbye! \n")
            break
        else:
            print("SaraGPT: Interesting! Tell me more.")

# main menu
name = input("Hi, My name is SaraGPT. What should I call you today?: ")
print(f"Hello {name}! What would you like to do today? Here are some options below:\n")
while True:
    print("Main menu: \n1. Calculator \n2. Guess my number game \n3. Math Quiz\n4. Rock Paper Scissors\n5. Mood Checker \n6. Exit\n")
    num = input("Enter the of the option you would like to choose: ")

#calculator
    if num == "1":
        print("\n--- Calculator ---\n")

        a = int(input("Yay! You chose the calculator option.\nEnter a number: "))
        b = int(input("Enter another number: "))
        operation = input("Enter a operation (add,subtract,divide or multiply): ").lower()
        x = calculator(a, b, operation)

        if x == -1:
            print("Invalid choice")
        else:
            print("The answer is",x)
        print("Good job! I will now redirect you to the main menu where you can continue using the calculator or explore something new!\n")
#guessmynumbergame
    elif num == "2":
        print("\n--- Guess my number game ---\n")

        print("You chose the number game! You have ten tries to guess my number which is between 1 and 100. Bet you can not guess my number!")
        num1 = random.randint(1,100)
        count = 0
        for i in range(10):
            guess = int(input("Enter a number: "))
            if guess > num1:
                print("The number is lower.")
                count += 1
            elif guess < num1:
                print("The number is higher.")
                count += 1
            elif guess == num1:
                count += 1
                print("Congratulations, you got the number in", count, "tries.")
                break
        if guess != num1:
            print("sorry you did not get the number right. the number is", num)
        print("Good job! I will now redirect you to the main menu where you can continue playing this game or explore something new!\n")
 #mathquiz    
    elif num == "3":
         
        print("\n--- Math Quiz ---\n")

        print("Woohoo! You chose the math quiz! In this math quiz, you will have 4 levels with a TIME LIMIT!: \n 1. Easy - 30 seconds\n 2. Medium - 20 seconds \n 3. Hard - 10 seconds \n 4. BOSS LEVEL - 5 SECONDS")
        level = int(input("Enter the number of what level you would like to choose: "))
        if level >= 1 and level <= 4:
            if level == 1:
                timer = 30
            elif level == 2:
                timer = 20
            elif level == 3:
                timer = 10
            else:
                timer = 5
            math_quiz(timer)
        else:
            print("Invalid choice.")
#rockpaperscissors  
    elif num == "4":
        print("\n--- Rock Paper Scissors ---\n")

        print("You chose Rock, Paper, Scissors.\nYou will have the option to choose one. You will have ten chances to beat the bot!")
        rps()
#moodchecker
    elif num == "5":
        mood_checker(name)
#exit
    elif num == "6":




        print(f"Goodbye {name}! Have a nice day!")
        break
   
    else:
        print("Invalid choice.")