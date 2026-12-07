# Course 3, Lesson 5: Could chance alone explain the result?
# A model of a class with no real preference: every choice is equally likely.
# Set the three numbers below from your own survey, then run it.

import random

# How many choices your question has.
CHOICES = 4
# How many answers you collected.
ANSWERS = 15
# How many answers your most popular choice got.
TOP_COUNT = 8

TRIALS = 10000

def one_survey():
    """Simulate one survey where every choice is equally likely. Return the biggest count."""
    counts = {}
    for answer in range(ANSWERS):
        pick = random.randint(1, CHOICES)
        counts[pick] = counts.get(pick, 0) + 1
    return max(counts.values())

as_big = 0
for trial in range(TRIALS):
    if one_survey() >= TOP_COUNT:
        as_big = as_big + 1

print("Simulated surveys:", TRIALS)
print("Surveys where the top choice got", TOP_COUNT, "or more:", as_big)
print("Percent:", round(as_big / TRIALS * 100, 1))
