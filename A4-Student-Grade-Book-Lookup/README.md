# A4: Student Grade Book Lookup

## What it does

Looks up a student's scores in a Python dictionary, offers to add a student who is not already listed, and calculates the average, highest score, number of scores above average, and descending score order.

## Skills demonstrated

Dictionaries, lists, conditional logic, loops, user input, numeric calculations, and sorting.

## How to run it

1. Install Python 3.
2. Open a terminal in this project folder.
3. Run:

```bash
python grade_book_lookup.py
```

## Screenshot

![A4: Student Grade Book Lookup running in the terminal](screenshot.png)

## Career Map discussion

**Prompt: What is an upsert, and why do databases use it instead of separate create and update steps? Why does it matter whether a function changes the original data or works on a copy?**

An upsert is a database operation that checks whether a record already exists. If it does, the database updates that record; if it does not, it inserts a new one. Using an upsert helps prevent duplicate records and combines the decision into one operation, which is especially useful when many users or systems are working with the same data. In my grade book, the program first checks whether a student's name is already in the dictionary before offering to add that student, which follows the same basic idea. Working on a copy also matters because changing the original data can create unexpected side effects for other parts of a program. For example, sorting a copied list of scores lets the program display the scores in order while preserving the original list.

## AI and outside-code disclosure

ChatGPT assisted with organizing this portfolio folder and drafting this README. The Python program in this folder is based on the course assignment code provided by the student. Review the code and this disclosure to make sure they accurately describe the work before submitting.
