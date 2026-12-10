"""
Grade Book Lookup
====================
ITSS 3311 - A4: Grade Book Lookup
Name: Landon Beauchamp
Date: 09/21/2026

This assignment is to practice how to use combines the extension challenges from both Lecture 6 and Lecture 7 
"""
# The students in the gradebook
grade_book = {
    "Andrew": [88, 90, 65],
    "Pennie": [92, 87, 95],
    "Melody": [97, 89, 93]
}
# Ask for a student name to look up
name = input("Enter a students name: ")
# Check to see if the student is in the grade book
if name in grade_book:
    scores = grade_book[name]
else: 
    print(f"{name} is not in the grade book")
    add = input(f"Would you like to add {name}? Enter Y or N: ").lower()
    if add == "y":
        raw_scores = input (f"Enter {name}'s scores, sperated by commas: ")
        print(f"{name} added!")
        pieces = raw_scores.split(",")
        scores = []
        for p in pieces:
            scores.append(int(p.strip()))
        grade_book[name] = scores
        print(f"{name}'s scores have been added.")
    else:
        print("Okay, not adding the student.")
        exit()
# Calculate the scores
average = sum(scores) / len(scores)
highest = max(scores)
# Scores above average
above_count = 0
for s in scores:
    if s > average:
        above_count += 1
# Highest to lowest
sorted_scores = sorted(scores, reverse=True)
# Report
print(f"{name}: {scores}")
print(f"Average: {average:.2f}")
print(f"Highest: {highest}")
print(f"Scores above average: {above_count}")
print(f"Sorted scores (highest to lowest): {sorted_scores}")
