# A4 – Student Grade Book Lookup

## What it does

This Python program stores student names and scores in a dictionary. It asks for a student name and looks up that student's scores. If the student is not in the grade book, the user can choose to add them and enter comma-separated scores. The program then calculates the average and highest score, counts scores above the average, and sorts the scores from highest to lowest.

## How to run it

1. Install Python 3.
2. Save the original A4 Python code as `grade_book_lookup.py` in this folder.
3. Run `python grade_book_lookup.py` from this folder.

## Screenshot

The screenshot below is taken from the uploaded A4 assignment document.

![A4 Grade Book Lookup](screenshots/grade_book_lookup.png)

## Career Map discussion

**Prompt:** What is an upsert, and why do databases use it instead of separate create and update steps?

An upsert is a database operation that checks whether a record already exists and then either updates it or creates it if it is missing. This is useful because a business does not have to run one process to add a customer and a separate process to update one. For example, a CRM system can receive new customer information and keep an existing customer record current without creating duplicates. It makes record management more organized and reliable.

## AI and outside-code disclosure

ChatGPT helped draft this README and the discussion response. The A4 code should be added from the original completed assignment document or source file. Update this statement if AI or outside code was used in the program itself.
