# Course 3, Lesson 6: What can a stranger do with your public key?
# This program makes five requests the way anyone holding the key could.
# It is complete. Set QUESTION_ID, then run it.

import os
import requests

url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
headers = {"apikey": key}
answers = url + "/rest/v1/survey_responses"

# Your question's id, as in Lesson 4.
QUESTION_ID = 1

def report(label, response):
    """Print one line: what was tried, the status code, and whether it was allowed."""
    if response.status_code < 300:
        print(label, "-", response.status_code, "allowed")
    else:
        print(label, "-", response.status_code, "refused")

every_row = {"id": "gt.0"}

response = requests.get(answers, headers=headers, timeout=10)
report("Read the answers", response)

response = requests.get(url + "/rest/v1/choices", headers=headers, params={"question_id": "eq." + str(QUESTION_ID)}, timeout=10)
report("Read the choices", response)
choices = response.json()

junk = {"question_id": QUESTION_ID, "grade": "K", "choice_id": choices[0]["id"]}
response = requests.post(answers, headers=headers, json=junk, timeout=10)
report("Add a made-up answer", response)

response = requests.patch(answers, headers=headers, params=every_row, json={"grade": "K"}, timeout=10)
report("Change every answer", response)

response = requests.delete(answers, headers=headers, params=every_row, timeout=10)
report("Delete every answer", response)
