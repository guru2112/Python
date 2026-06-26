questions = [
    ["What is the capital of India?", "A. Mumbai", "B. New Delhi", "C. Kolkata", "D. Chennai"],
    ["What is the largest planet in our solar system?", "A. Earth", "B. Mars", "C. Jupiter", "D. Saturn"],
    ["What is the Year when Independence of India was achieved?", "A. 1945", "B. 1947", "C. 1950", "D. 1952"],
    ["What is the chemical symbol for gold?", "A. Au", "B. Ag", "C. Fe", "D. Hg"],
    ["What is the largest ocean on Earth?", "A. Atlantic Ocean", "B. Indian Ocean", "C. Arctic Ocean", "D. Pacific Ocean"],
]

answers = ["B", "C", "B", "A", "D"]
amount_list = [500, 1000, 1500, 2000, 2500]

amount = 0

print("Welcome to the Quiz!")

print("\n1: Start The Game")
print("2: Exit")

choice = input("Enter your choice: ")

match choice:
    case "1":
        completed = True

        for i in range(len(questions)):
            print(f"\nQuestion {i + 1}")
            
            for item in questions[i]:
                print(item)

            ans = input("Enter your answer (A/B/C/D): ").upper()

            while ans not in ["A", "B", "C", "D"]:
                print("Enter a valid option!")
                ans = input("Enter your answer (A/B/C/D): ").upper()

            if ans == answers[i]:
                print("Correct!")
                amount += amount_list[i]
                print("Total Current Winning:", amount)
            else:
                print("Wrong!")
                print("Total Winning:", amount)
                completed = False
                break    

        if completed:
            print("\nCongratulations! You completed the game!")
            print("Final Winning Amount:", amount)

        print("\n 1: Restart")
        print("\n 2:Exit")

        next_step = input("Enter your next step: ")

        match next_step:
            case "1":
                amount=0
                print(amount)

            case "2":
                print("Bye Bye!")

            case _:
                 print("Invalid choice!")

    case "2":
        print("Bye Bye!")

    case _:
        print("Invalid choice!")