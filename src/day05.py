from pathlib import Path
from itertools import product
import re
import sys
sys.setrecursionlimit(100_000)

RES = Path(__file__).parent.parent / "resources" / "day05"
ex = (RES / "example.txt").read_text()
data = (RES / "input.txt").read_text()

def remove_brackets(string):
    if string.startswith("[") and string.endswith("]"):
        return string[1:-1]
    return string

def octal(string):
    num = int(string)
    result = 0
    i = 0
    while num > 0:
        result += (num % 8) * (10 ** i)
        num //= 8
        i += 1
    return str(result)

def process_button(button, answer):
    button = remove_brackets(button)

    if button == "bksp":
        if len(answer) == 1:
            answer = "0"
        else:
            answer = answer[:-1]

    elif button == "NULL":
        pass

    elif button == "oct":
        answer = octal(answer)

    elif re.fullmatch(r"[0-9]+->[0-9]+", button):
        start, end = button.split("->")
        answer = str(int(answer.replace(start, end)))

    elif re.fullmatch(r"/[0-9]+", button):
        answer = str(int(answer) // int(button[1:]))

    elif re.fullmatch(r"\*[0-9]+", button):
        answer = str(int(answer) * int(button[1:]))
        
    elif re.fullmatch(r"[0-9]+", button):
        if answer == "0":
            answer = ""
        answer = answer + button
    
    return answer

def detect_buttons(input_string):
    buttons = []
    current_button = ""
    in_brackets = False
    
    for char in input_string:
        if char == "[":
            in_brackets = True
            current_button += char
        elif char == "]":
            in_brackets = False
            current_button += char
            buttons.append(current_button)
            current_button = ""
        elif in_brackets:
            current_button += char
            
    return buttons

def process_input_1(input_string):
    buttons = ["[NULL]"] + detect_buttons(input_string)
    answer = "0"
    answer_list = []
    
    combos = list(product(buttons, repeat=3))
    for combo in combos:
        answer = "0"
        for button in combo:
            answer = process_button(button, answer)
        if answer in answer_list:
            continue
        answer_list.append(answer)
    
    return sum(map(int, answer_list))

def process_input_2(input_string, ):
    buttons = detect_buttons(input_string)
    seen = set()
    
    def explore(answer):
        if len(answer) > 4 or answer in seen:
            return
        seen.add(answer)
        for button in buttons:
            explore(process_button(button, answer))
        
    explore("0")
    
    return sum(map(int, seen))

    

print(process_input_1(data))
print(process_input_2(data))