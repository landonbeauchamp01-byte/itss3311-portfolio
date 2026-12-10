# A6: Hero Builder Part 2

## What it does

Creates a hero profile, validates the hero name, ID, and email with regular expressions, saves hero details to a text file, and offers to load a saved hero on a later run.

## Skills demonstrated

Python functions, regular expressions, input validation, dictionaries, file input/output, exception handling, and random number generation.

## How to run it

1. Install Python 3.
2. Open a terminal in this project folder.
3. Run:

```bash
python hero_builder_part2.py
```

## Screenshot

![A6: Hero Builder Part 2 running in the terminal](screenshot.png)

## Career Map discussion

**Prompt: What is an ETL pipeline and how is it different from an ELT pipeline? How do companies manage data quality at scale inside a cloud data warehouse like Snowflake?**

ETL stands for Extract, Transform, Load. Data is collected from one or more sources, cleaned or changed into the required format, and then loaded into the destination. ELT stands for Extract, Load, Transform: the raw data is loaded first, and the transformations happen inside the destination platform, such as a cloud data warehouse. At scale, companies manage data quality by validating required fields and formats, checking for missing or duplicate records, testing relationships between tables, and monitoring data pipelines for failures or unexpected changes. Tools such as dbt can automate repeatable data tests and transformations. My Hero Builder project uses the same basic principle on a smaller scale: it checks the hero's name, ID, and email before saving the profile, helping prevent invalid data from entering the saved file.

## AI and outside-code disclosure

ChatGPT assisted with organizing this portfolio folder and drafting this README. The Python program in this folder is based on the course assignment code provided by the student. Review the code and this disclosure to make sure they accurately describe the work before submitting.
