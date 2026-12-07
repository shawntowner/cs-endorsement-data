# Course 3, Lesson 4: Collect survey answers
# Two lines are left for you to finish. Each is marked YOUR TURN.

import os
import requests

url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
headers = {"apikey": key}

# Your question's id, from the SQL Editor, and the grade you are surveying.
QUESTION_ID = 1
GRADE = "7"

def read_table(table, wanted):
    """Read rows from one table. Return them as a list of dictionaries."""
    response = requests.get(url + "/rest/v1/" + table, headers=headers, params=wanted)
    return response.json()

def save(choice_id):
    """Add one response row. Return the status code."""
    # YOUR TURN 1: build the row to send. See the lesson page, section 04.
    row = {}
    response = requests.post(url + "/rest/v1/survey_responses", headers=headers, json=row)
    return response.status_code

question = read_table("survey_questions", {"id": "eq." + str(QUESTION_ID)})[0]
choices = read_table("choices", {"question_id": "eq." + str(QUESTION_ID), "order": "sort_order"})

print(question["question"])
number = 1
for choice in choices:
    print(number, choice["label"])
    number = number + 1
print("Type the number of an answer and press Enter. Type done to stop.")

saved = 0
while True:
    typed = input("Answer: ").strip().lower()
    if typed == "done":
        break
    # YOUR TURN 2: replace False with the test for a bad entry. See the lesson page, section 04.
    elif False:
        print("Not one of the numbers. No row was saved.")
    else:
        code = save(choices[int(typed) - 1]["id"])
        if code == 201:
            saved = saved + 1
            print("Saved. Total this session:", saved)
        else:
            print("Not saved. Status code:", code)

print("Rows saved this session:", saved)
