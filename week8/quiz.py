import html
import requests
from datetime import datetime

try:
    from usefulstuff.func import color
except ModuleNotFoundError:
    print("\033[33mrun:\n& 'C:\\Users\\123\\AppData\\Local\\Python\\pythoncore-3.14-64\\python.exe' -m week8.quiz\033[0m")
    quit()
# run the file as module!! dont use the full file name cuz it wont see usefulstuff
# & 'C:\Users\123\AppData\Local\Python\pythoncore-3.14-64\python.exe' -m week8.quiz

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
    category = input("Pick your Category?\n(Y/N):").capitalize()
    if category == "Y":
        cate_help = requests.get("https://opentdb.com/api_category.php")
        cate_data = cate_help.json()
        cate = cate_data['trivia_categories']
        for item in cate:
            print(f"{item['id']}: {item['name']}")
        user_cate = int(input("Type your number!: "))
    else:
        print(f"Default is {color("Video Games", 5)} lol")
        user_cate = 15
    
    response = requests.get(f"https://opentdb.com/api.php?amount=10&category={user_cate}&difficulty=easy&type=boolean")
    data = response.json()
    if data["response_code"] != 0:
        print(f"opentdb returned error code {color(data['response_code'], 1)}")
        logout = "Y"
    results = data['results']
    print(f"Trivia for {color(results[0]['category'], 5)}!")
    print(color("Now Starting!", 3))
    for item in results:
        question = html.unescape(item['question'])
        correct_answer = html.unescape(item['correct_answer'])
        print(question)

        user_input = input("True or False?\n(T/F): ").capitalize()
        user_answer = tfconverter(user_input)
        if str(user_answer) == str(correct_answer):
            print(f"{color("Bingo!",2)}")
            score += 1
        else:
            print(f"the correct answer was {color(correct_answer, 1)}") 


    if score > 5:
        print(f"your score is {color(score, 2)}")
    else:
        print(f"your score is {color(score, 1)}")

    #write score with datetime
    with open("week8/quiz_score.csv", "a") as file:
        file.write(f"{score},{str(datetime.now())},{results[0]['category']}\n")
        print("score logged!")

    score = 0
    logout = input("Go again? :D\n(Y/N): ").capitalize()

print("See you next time!")