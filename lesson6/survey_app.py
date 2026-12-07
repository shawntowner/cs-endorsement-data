# Course 3, Lesson 6: The survey app
# One program that shows the results and collects answers.
# Three parts are left for you to finish. Each is marked YOUR TURN.

import os
import requests

url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
headers = {"apikey": key}

# Your question's id and the grade you are surveying, as in Lesson 4.
QUESTION_ID = 1
GRADE = "7"

def read_table(table, wanted):
    """Read rows from one table. Return a list of dictionaries, or an empty list if the request was refused."""
    response = requests.get(url + "/rest/v1/" + table, headers=headers, params=wanted, timeout=10)
    if response.status_code != 200:
        print("Could not read", table, "- status code", response.status_code)
        return []
    return response.json()

def save(choice_id):
    """Add one response row. Return the status code."""
    row = {"question_id": QUESTION_ID, "grade": GRADE, "choice_id": choice_id}
    response = requests.post(url + "/rest/v1/survey_responses", headers=headers, json=row, timeout=10)
    return response.status_code

def show_results(choices):
    """Print how many answers each choice has."""
    responses = read_table("survey_responses", {"question_id": "eq." + str(QUESTION_ID)})
    counts = {}
    for response in responses:
        counts[response["choice_id"]] = counts.get(response["choice_id"], 0) + 1
    print("Answers so far:", len(responses))
    for choice in choices:
        # YOUR TURN 1: print this choice's label and its count. See the lesson page, section 05.
        pass

def add_answer(choices):
    """Ask for one answer and save it. Explain a refusal in plain words."""
    number = 1
    for choice in choices:
        print(number, choice["label"])
        number = number + 1
    typed = input("Answer number: ").strip()
    if not typed.isdigit() or int(typed) < 1 or int(typed) > len(choices):
        print("Not one of the numbers. No row was saved.")
        return
    code = save(choices[int(typed) - 1]["id"])
    if code == 201:
        print("Saved.")
    # YOUR TURN 2: add an elif for status code 401 that prints "This survey is closed. No row was saved."
    else:
        print("Not saved. Status code:", code)

questions = read_table("survey_questions", {"id": "eq." + str(QUESTION_ID)})
choices = read_table("choices", {"question_id": "eq." + str(QUESTION_ID), "order": "sort_order"})

if len(questions) == 0 or len(choices) == 0:
    print("The question or its choices could not be read. Check QUESTION_ID and your secrets.")
else:
    print(questions[0]["question"])
    while True:
        print()
        print("1 Show the results")
        print("2 Add an answer")
        print("3 Quit")
        pick = input("Choose 1, 2 or 3: ").strip()
        if pick == "1":
            show_results(choices)
        elif pick == "2":
            add_answer(choices)
        # YOUR TURN 3: add an elif that ends the loop when pick is "3".
        else:
            print("Type 1, 2 or 3.")
