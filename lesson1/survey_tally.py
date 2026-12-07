# Course 3, Lesson 1: Survey tally
# How did you get to school today? One answer per student.

responses = ["bus", "car", "bus", "walk", "bus", "car", "bus"]

def tally(answers):
    """Count how many times each answer appears."""
    counts = {}
    for answer in answers:
        counts[answer] = counts.get(answer, 0) + 1
    return counts

def percent(part, whole):
    """Return part out of whole as a percent, rounded to one decimal place."""
    return round(part / whole * 100, 1)

counts = tally(responses)
for answer in counts:
    share = percent(counts[answer], len(responses))
    if share > 50:
        print(answer, counts[answer], share, "majority")
    else:
        print(answer, counts[answer], share)
