# A6 – Hero Builder Part 2

## What it does

This program validates hero information using regular expressions. It checks that the hero name contains only letters and spaces, the hero ID contains three letters followed by three digits, and the guild email follows an email pattern. It stores the hero's name, role, ID, and email in a dictionary, saves the information to `hero_save.txt`, and can load saved hero information on a later run. It also includes a random damage roll and a level-up option.

## How to run it

1. Install Python 3.
2. Open a terminal in this folder.
3. Run `python hero_builder_part2.py`.
4. Follow the prompts. The program creates `hero_save.txt` when a hero is saved.

## Screenshot

Add a screenshot of the program running to the `screenshots` folder.

## Career Map discussion

**Prompt:** What is an ETL pipeline and how is it different from an ELT pipeline?

An ETL pipeline extracts data, transforms or cleans it, and then loads it into the destination system. ELT loads the raw data first and then transforms it inside the destination system, such as a cloud data warehouse. Both approaches help companies prepare information so it can be used for reporting and business decisions. The input validation and saving in this project connect to the same idea because data should be checked and organized before a business relies on it.

## AI and outside-code disclosure

ChatGPT helped draft this README and the discussion response. The uploaded Python file is the provided A6 assignment code. Update this statement if AI or outside code was used to create or change the program code.
