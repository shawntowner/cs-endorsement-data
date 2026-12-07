# Course 3, Lesson 3: Walk the DNS hierarchy
# Read a name right to left. Each level down adds one more name on the left.

import os
import requests

host = os.environ.get("SUPABASE_URL").replace("https://", "")
zones = [".", "co", "supabase.co"]

def ask(name, record_type):
    """Ask Google's public DNS one question. Return the list of answers."""
    settings = {"name": name, "type": record_type}
    response = requests.get("https://dns.google/resolve", params=settings)
    return response.json().get("Answer", [])

for zone in zones:
    print("Name servers for", zone)
    answers = ask(zone, "NS")
    if len(answers) == 0:
        print("   none of its own: the level above answers for it")
    for record in answers:
        print("  ", record["data"])

print("Address of", host)
for record in ask(host, "A"):
    print("  ", record["data"], "remembered for", record["TTL"], "seconds")
