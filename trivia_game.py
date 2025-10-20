"""
Filename: trivia_game.py
Author: <Givens, CJ>
Created: <09/11/2025>
Instructor: Holtslander
"""
print("Welcome to the Trivia Game!")
print("Answer the questions exactly as requested.")
print("Correct answers: +2 points, Incorrect answers: -1 point (score won't go below zero).")
print("Let's start!\n")

score = 0
correct_count = 0


q1 = input("1) What color is the sky on a clear day? (Answer with lowercase): ")
if q1 == "blue":
    print("Correct!")
    score += 2
    correct_count += 1
else:
    print("Incorrect.")
    if score >= 1:
        score -= 1


q2 = input("2) What is 2 + 2? (Enter the number): ")
if q2 == "4":
    print("Correct!")
    score += 2
    correct_count += 1
else:
    print("Incorrect.")
    if score >= 1:
        score -= 1


q3 = input("3) What do cows drink? (Answer with lowercase): ")
if q3 == "water":
    print("Correct!")
    score += 2
    correct_count += 1
else:
    print("Incorrect.")
    if score >= 1:
        score -= 1


q4 = input("4) How many legs does a spider have? (Enter the number): ")
if q4 == "8":
    print("Correct!")
    score += 2
    correct_count += 1
else:
    print("Incorrect.")
    if score >= 1:
        score -= 1


q5= input("5) What color are bananas? (Answer with lowercase): ")
if q5 == "yellow":
    print("Correct!")
    score += 2
    correct_count += 1
else:
    print("Incorrect.")
    if score >= 1:
        score -= 1


q6 = input("6) What is 5 - 3? (Enter the number): ")
if q6 == "2":
    print("Correct!")
    score += 2
    correct_count += 1
else:
    print("Incorrect.")
    if score >= 1:
        score -= 1


q7 = input("7) What shape has three sides? (Answer with lowercase): ")
if q7 == "triangle":
    print("Correct!")
    score += 2
    correct_count += 1
else:
    print("Incorrect.")
    if score >= 1:
        score -= 1


q8 = input("8) What is the opposite of 'up'? (Answer with lowercase): ")
if q8 == "down":
    print("Correct!")
    score += 2
    correct_count += 1
else:
    print("Incorrect.")
    if score >= 1:
        score -= 1


q9 = input("9) How many days are in a week? (Enter the number): ")
if q9 == "7":
    print("Correct!")
    score += 2
    correct_count += 1
else:
    print("Incorrect.")
    if score >= 1:
        score -= 1


q10 = input("10) What animal barks? (Answer with lowercase): ")
if q10 == "dog":
    print("Correct!")
    score += 2
    correct_count += 1
else:
    print("Incorrect.")
    if score >= 1:
        score -= 1

print(f"\nYou answered {correct_count} questions correctly.")
print(f"Your total score is: {score} points.")
print("Thank you for playing the Trivia Game!")