import random

# -------- Number Guessing Game --------
def number_guessing():
    number = random.randint(1,10)
    guess = int(input("Guess a number between 1 and 10: "))
    if guess == number:
        print("Correct!")
    else:
        print("Wrong! Number was", number)


# -------- Calculator --------
def calculator():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("1.Add 2.Subtract 3.Multiply 4.Divide")
    choice = input("Choose operation: ")

    if choice == "1":
        print("Result:", a + b)
    elif choice == "2":
        print("Result:", a - b)
    elif choice == "3":
        print("Result:", a * b)
    elif choice == "4":
        print("Result:", a / b)


# -------- Quiz Game --------
def quiz():
    score = 0

    ans = input("Capital of India? ")
    if ans.lower() == "delhi":
        score += 1

    ans = input("2 + 2 = ? ")
    if ans == "4":
        score += 1

    print("Your score:", score)


# -------- Anagram Solver --------
def anagram():
    word = input("Enter a word: ")
    anagrams = [''.join(random.sample(word,len(word))) for _ in range(3)]
    print("Possible anagrams:", anagrams)


# -------- Hangman --------
def hangman():
    words = ["python","game","code"]
    word = random.choice(words)
    guess = input("Guess the word: ")
    if guess == word:
        print("Correct!")
    else:
        print("Wrong! Word was", word)


# -------- Tic Tac Toe (simple) --------
def tic_tac_toe():
    print("Simple Tic Tac Toe placeholder game")
    print("Game logic can be expanded later")


# -------- Main Menu --------
while True:
    print("\n=== GAME HUB ===")
    print("1. Number Guessing Game")
    print("2. Calculator")
    print("3. Quiz Game")
    print("4. Anagram Solver")
    print("5. Hangman")
    print("6. Tic Tac Toe")
    print("7. Exit")

    choice = input("Choose a game: ")

    if choice == "1":
        number_guessing()
    elif choice == "2":
        calculator()
    elif choice == "3":
        quiz()
    elif choice == "4":
        anagram()
    elif choice == "5":
        hangman()
    elif choice == "6":
        tic_tac_toe()
    elif choice == "7":
        break
    else:
        print("Invalid choice")
