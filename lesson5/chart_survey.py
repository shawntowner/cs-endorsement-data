# Course 3, Lesson 5: Chart the survey answers
# Three lines are left for you to finish. Each is marked YOUR TURN.

import os
import requests
import matplotlib.pyplot as plt

url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
headers = {"apikey": key}

# Your question's id, the same one you used in Lesson 4.
QUESTION_ID = 1
# A grade with fewer answers than this is not reported on its own.
SMALLEST_GROUP = 5

def read_table(table, wanted):
    """Read rows from one table. Return them as a list of dictionaries."""
    response = requests.get(url + "/rest/v1/" + table, headers=headers, params=wanted)
    return response.json()

question = read_table("survey_questions", {"id": "eq." + str(QUESTION_ID)})[0]
choices = read_table("choices", {"question_id": "eq." + str(QUESTION_ID), "order": "sort_order"})
responses = read_table("survey_responses", {"question_id": "eq." + str(QUESTION_ID)})

total = len(responses)
print(question["question"])
print("Answers:", total)

# Count the answers for each choice.
counts = {}
for response in responses:
    # YOUR TURN 1: add 1 to the count for this response's choice_id. See the lesson page, section 02.
    pass

labels = []
heights = []
for choice in choices:
    labels.append(choice["label"])
    heights.append(counts.get(choice["id"], 0))
    print(choice["label"], counts.get(choice["id"], 0))

# Count the answers from each grade, and leave out any grade with too few.
by_grade = {}
for response in responses:
    by_grade[response["grade"]] = by_grade.get(response["grade"], 0) + 1

for grade in by_grade:
    if by_grade[grade] < SMALLEST_GROUP:
        print("Grade", grade, "has fewer than", SMALLEST_GROUP, "answers, so it is not shown.")
    else:
        print("Grade", grade, "gave", by_grade[grade], "answers")

if total == 0:
    print("No answers yet, so no chart was drawn.")
else:
    # YOUR TURN 2: give the bars a color. See the lesson page, section 03.
    plt.bar(labels, heights)
    # YOUR TURN 3: add a title, using the question. See the lesson page, section 03.
    plt.ylabel("Number of answers")
    chart_file = os.path.join(os.path.dirname(__file__), "survey_chart.png")
    plt.savefig(chart_file)
    print("Chart saved as", chart_file)
