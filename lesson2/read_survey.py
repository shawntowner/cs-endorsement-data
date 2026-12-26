#  Course 3, Lesson 2: Read the survey table

import os
import requests

url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")

address = url + "/rest/v1/survey_responses"
response = requests.get(address, headers={"apikey": key})
print("Status code:", response.status_code)

if response.status_code == 200:
    rows = response.json()
    print("Rows returned:", len(rows))
    counts = {}
    for row in rows:
        print(row["id"], row["grade"], row["answer"])
        counts[row["answer"]] = counts.get(row["answer"], 0) + 1
    print("Tally:", counts)
else:
    print("Supabase says:", response.json())
