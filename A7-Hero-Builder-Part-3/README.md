# A7 – Hero Builder Part 3

## What it does

This program expands the Hero Builder with safer input handling, assertions, exception handling, and tests. It checks that the damage bonus and total damage are not negative, asks for a valid hero level and number of battle rounds, handles a missing or corrupted save file, and calculates total and average battle damage. It includes tests for a zero-round battle, negative total damage, and the level-up boundary.

## How to run it

1. Install Python 3.
2. Open a terminal in this folder.
3. Run `python hero_builder_part3.py`.
4. Follow the prompts. The program runs its tests before starting the battle report.

## Screenshot

Add a screenshot of the program running to the `screenshots` folder.

## Career Map discussion

**Prompt:** What is a unit test, and how do teams use automated tests in continuous integration?

A unit test checks one small part of a program, such as a function, to make sure it produces the expected result. Teams use automated tests in continuous integration so tests run whenever code is changed or submitted. This helps developers catch problems early instead of waiting until the whole application is finished. It connects to Hero Builder because checking functions and edge cases helps prevent failures before software reaches users.

## AI and outside-code disclosure

ChatGPT helped draft this README and the discussion response. The uploaded Python file is the provided A7 assignment code. Update this statement if AI or outside code was used to create or change the program code.
