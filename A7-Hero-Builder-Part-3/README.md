# A7: Hero Builder Part 3

## What it does

Runs a battle simulation and produces a battle report. It validates level and round inputs, handles missing or malformed save data, calculates average damage safely, checks level-up logic, and runs assertion-based tests.

## Skills demonstrated

Functions, loops, input validation, file handling, exceptions, assertions, automated tests, and debugging.

## How to run it

1. Install Python 3.
2. Open a terminal in this project folder.
3. Run:

```bash
python hero_builder_part3.py
```

## Screenshot

![A7: Hero Builder Part 3 running in the terminal](screenshot.png)

## Career Map discussion

**Prompt: What is a unit test, and how do teams use automated tests in continuous integration? When should code raise an exception, and when should it use an assertion?**

A unit test checks one small part of a program, usually an individual function, to confirm that it produces the expected result for given inputs. In continuous integration, an automated system runs tests whenever developers submit code changes. If a test fails, the team can investigate the problem before the change is merged or released. A program should raise an exception when it encounters an error that needs to be reported or handled, such as invalid user input or a missing file. An assertion is different: it checks an assumption that should always be true inside the code, often to help developers find bugs. Assertions should not replace input validation. In my Hero Builder project, exception handling protects the program from problems such as missing or damaged save data, while assertions help check that functions behave correctly in tests.

## AI and outside-code disclosure

ChatGPT assisted with organizing this portfolio folder and drafting this README. The Python program in this folder is based on the course assignment code provided by the student. Review the code and this disclosure to make sure they accurately describe the work before submitting.
