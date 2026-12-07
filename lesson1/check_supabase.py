# Course 3, Lesson 1: Check the Supabase connection

import os
import socket
import requests

url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")

if url is None or key is None:
    print("A secret is missing. Stop the codespace, reopen it, and run again.")
else:
    host = url.replace("https://", "")
    print("DNS lookup:", host, "is at", socket.gethostbyname(host))
    response = requests.get(url + "/auth/v1/health", headers={"apikey": key})
    print("Status code:", response.status_code)
    print("Round trip:", round(response.elapsed.total_seconds() * 1000), "milliseconds")
    print("Supabase says:", response.json())
