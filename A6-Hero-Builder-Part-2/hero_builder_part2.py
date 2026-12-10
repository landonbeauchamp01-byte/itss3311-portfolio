"""
Hero builder part 2
Landon Beauchamp
10/12/2026
Validates hero information using regex and saves/loads heroes from a file
"""
import re
import random

SAVE_FILE = "hero_save.txt"

def create_hero():

    while True:
        name = input("Enter hero name: ")
        if re.fullmatch(r"[A-Za-z ]+", name):
            break
        print("Invalid name - letters and spaces only. Try again.")

    role = input("Enter hero role: ")

    while True:
        hero_id = input("Enter hero ID (3 letters + 3 digits, e.g. ZAR123): ")
        if re.fullmatch(r"[A-Za-z]{3}[0-9]{3}", hero_id):
            break
        print("Invalid hero ID. Try again.")

    while True:
        email = input("Enter guild email: ")
        if re.fullmatch(r"[\w\.-]+@[\w\.-]+\.\w+", email):
            break
        print("Invalid email. Try again.")

    hero = {
        "name": name,
        "role": role,
        "id": hero_id,
        "email": email,
        "level": 1
    }

    print(f"{name} the {role} has entered the realm!")

    return hero

def roll_damage():
    damage = random.randint(1, 20)
    print(f"Damage rolled: {damage}")
    return damage

def level_up(hero):
    hero["level"] += 1
    print(f"{hero['name']} reached level {hero['level']}!")
    return hero

def save_hero(hero):
    # Save hero data to a text file
    with open(SAVE_FILE, "w") as file:
        file.write(hero["name"] + "\n")
        file.write(hero["role"] + "\n")
        file.write(hero["id"] + "\n")
        file.write(hero["email"] + "\n")

    print("Hero saved!")

def load_hero():
    try:
        with open(SAVE_FILE, "r") as file:
            name = file.readline().strip()
            role = file.readline().strip()
            hero_id = file.readline().strip()
            email = file.readline().strip()

        choice = input(f"Saved hero found. Load {name}? (Y/N): ")

        if choice.lower() == "y":
            print(
                f"Welcome back, {name} the {role}! "
                f"(ID: {hero_id}, Email: {email})"
            )
            return True
    except FileNotFoundError:
        print("No saved hero found. Let's create one!")
    return False
# Main Program
loaded = load_hero()
if not loaded:
    hero = create_hero()
    save_hero(hero)

    roll_damage()

    choice = input("Level up hero? (Y/N): ")
    if choice.lower() == "y":
        level_up(hero)