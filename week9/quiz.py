from datetime import datetime
import csv
import random

def color(string:str, n:int=
    "0B,1R,2GR,3Y,4BL,5P,6C,7W"
    ):
    """c stands for change, pass string and n stands for color number"""
    result = f"\033[3{n}m{str(string)}\033[0m"
    return result

def tfconverter(s):
    if s == "T":
        s = "True"
    if s == "F":
        s = "False"
    return s

score = 0
logout = "Y"

print(f"Welcome to a {color("Quiz", 3)}!")

while logout.capitalize() != "N":
    with open("week9/questions.csv") as file:
        rows = list(csv.DictReader(file))
        # print(rows)
        #ver1 failed refer to codes/failed.py
        #ver2 below
        questions = []
        while len(questions) < 5:
            number = random.randint(1, 50)
            if number not in questions:
                questions.append(number)
        # print(questions)
        
        for que in questions:
            for row in rows:
                if row['id'] == str(que):
                    print(row['question'])
                    print(f"True or False?")
                    answer = input("(T/F): ").capitalize()
                    answer = tfconverter(answer)
                    if answer == row['correct_answer']:
                        score += 1
                        print(color("Bingo!", 2))
                    else:
                        print(f"the correct answer was {color(row['correct_answer'], 1)}.")

    if score > 2:
        print(color(f"{score}/5", 2))
    else:
        print(color(f"{score}/5", 1))

    #write score with datetime
    try:
        with open("week9/quiz_score.csv", "a") as file:
            file.write(f"{score},{str(datetime.now())}\n")
            print("score logged!")
    except FileNotFoundError:
        with open("week9/quiz_score.csv", "w") as file:
            file.write("score,date\n")

    score = 0
    logout = input("Go again? :D\n(Y/N): ").capitalize()

print("See you next time!")