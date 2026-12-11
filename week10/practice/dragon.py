import html
import requests

def color(string:str, n:int="0B,1R,2GR,3Y,4BL,5P,6C,7W"):
    return f"\033[3{n}m{str(string)}\033[0m"

def tfconverter(s):
    if s == "T":
        s = "True"
    if s == "F":
        s = "False"
    return s

class Dragon:
    def __init__(self, is_correct:bool):
        self.is_correct = is_correct

    def get_quiz(self):
        response = requests.get(f"https://opentdb.com/api.php?amount=1&category={15}&difficulty=easy&type=boolean")
        data = response.json()
        if data["response_code"] != 0:
            print(f"Debug:\nopentdb returned error code {color(data['response_code'], 1)}")
            logout = "Y"
        results = data['results']
        for item in results:
            question = html.unescape(item['question'])
            correct_answer = html.unescape(item['correct_answer'])
            print(question)

            user_input = input("True or False?\n(T/F): ").capitalize()
            user_answer = tfconverter(user_input)
            if str(user_answer) == str(correct_answer):
                print(f"{color("Bingo!",2)}")
                self.is_correct = True
            else:
                print(f"{color("Wrong.", 1)}") 

dragon1 = Dragon(False)
dragon1.get_quiz()