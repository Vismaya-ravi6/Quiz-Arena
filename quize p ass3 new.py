# -----------------------------------------
# Project 2: MCQ Quiz Game with Difficulty
# Author: Vismaya G R
# Description:
#   A fun multiple-choice quiz with difficulty levels,
#   shuffled questions, score tracking, and detailed feedback.
# -----------------------------------------

import random
def start_quiz():
    print("🌟 Welcome to the Python Quiz Arena 🌟")
    print("Select your challenge level:")
    print("1. Easy\n2. Medium\n3. Hard")
    # Take difficulty input
    level = input("Enter 1, 2, or 3: ").strip()
    # Question database
    # Format: (Question, {options}, correct_key, explanation)
    quiz_questions = {
        "easy": [
            ("In Python, which word is used when creating a function?",
             {"a": "func", "b": "define", "c": "def", "d": "function"},
             "c", "'def' is the reserved keyword to define a function in Python."),

            ("What is 5 plus 3?",
             {"a": "7", "b": "8", "c": "9", "d": "10"},
             "b", "5 added to 3 equals 8."),

            ("Pick the fruit from this list:",
             {"a": "Carrot", "b": "Apple", "c": "Spinach", "d": "Potato"},
             "b", "Apples are fruits, while the others are vegetables."),

            ("What color is the clear daytime sky?",
             {"a": "Blue", "b": "Green", "c": "Yellow", "d": "Red"},
             "a", "The blue color comes from the scattering of sunlight."),

            ("Which one is a pet animal?",
             {"a": "Tiger", "b": "Elephant", "c": "Dog", "d": "Lion"},
             "c", "Dogs are domesticated and often kept as pets."),
        ],

        "medium": [
            ("Which gas is needed by plants for photosynthesis?",
             {"a": "Oxygen", "b": "Nitrogen", "c": "Carbon dioxide", "d": "Helium"},
             "c", "Plants absorb carbon dioxide to produce energy."),

            ("What is the smallest prime number?",
             {"a": "1", "b": "2", "c": "3", "d": "5"},
             "b", "2 is the first prime number and the only even one."),

            ("Who is called the Father of Computers?",
             {"a": "Alan Turing", "b": "Charles Babbage", "c": "Bill Gates", "d": "John von Neumann"},
             "b", "Charles Babbage designed the concept of the modern computer."),

            ("Which planet is known as the Red Planet?",
             {"a": "Earth", "b": "Mars", "c": "Jupiter", "d": "Venus"},
             "b", "Mars looks red because of iron oxide on its surface."),

            ("Approximate value of Pi is:",
             {"a": "2.14", "b": "3.14", "c": "4.13", "d": "3.41"},
             "b", "Pi is about 3.14 — the ratio of a circle's circumference to its diameter."),
        ],

        "hard": [
            ("Which data structure follows Last In First Out (LIFO)?",
             {"a": "Queue", "b": "Stack", "c": "List", "d": "Tuple"},
             "b", "Stacks operate on the LIFO principle."),

            ("Who invented the Python programming language?",
             {"a": "James Gosling", "b": "Dennis Ritchie", "c": "Guido van Rossum", "d": "Tim Berners-Lee"},
             "c", "Python was created by Guido van Rossum in 1991."),

            ("What does HTTP stand for?",
             {"a": "HyperText Transfer Protocol", "b": "High Transfer Text Protocol", "c": "Hyper Transfer Text Program", "d": "None of these"},
             "a", "HTTP is short for HyperText Transfer Protocol."),

            ("Which sorting method has average O(n log n) complexity?",
             {"a": "Bubble Sort", "b": "Merge Sort", "c": "Insertion Sort", "d": "Selection Sort"},
             "b", "Merge Sort consistently achieves O(n log n) on average."),

            ("Binary for the decimal number 10 is:",
             {"a": "1010", "b": "1001", "c": "1100", "d": "1110"},
             "a", "10 in decimal equals 1010 in binary."),
        ]
    }
    # Choose difficulty
    if level == "1":
        selected_questions = quiz_questions["easy"]
    elif level == "2":
        selected_questions = quiz_questions["medium"]
    elif level == "3":
        selected_questions = quiz_questions["hard"]
    else:
        print("Invalid choice! Starting Easy mode.")
        selected_questions = quiz_questions["easy"]
    # Shuffle questions so order changes each run
    random.shuffle(selected_questions)
    # Track score
    points_earned = 0
    # Loop through all questions
    for q_no, (question, choices, correct, detail) in enumerate(selected_questions, start=1):
        print(f"\nQ{q_no}: {question}")
        for opt_key, opt_val in choices.items():
            print(f"  {opt_key}) {opt_val}")
        user_choice = input("Your answer (a/b/c/d): ").strip().lower()
        while user_choice not in choices:
            user_choice = input("Please enter a valid option (a/b/c/d): ").strip().lower()
        if user_choice == correct:
            print("🎯 Nice! You nailed it.")
            points_earned += 1
        else:
            print(f"❌ Oops! Correct answer: {correct}) {choices[correct]}")
        print(f"💡 {detail}")
        print(f"Current Score: {points_earned}/{q_no}")
    # Final summary
    print("\n🏆 Quiz Over!")
    print(f"Your Final Score: {points_earned}/{len(selected_questions)}")
    percent = (points_earned / len(selected_questions)) * 100
    print(f"Percentage: {percent:.1f}%")

    if percent == 100:
        print("🎉 Perfect! You're unstoppable!")
    elif percent >= 60:
        print("👍 Well done! Keep it up.")
    else:
        print("📚 Keep practicing, you’ll get there!")

# Run program
if __name__ == "__main__":
    start_quiz()
