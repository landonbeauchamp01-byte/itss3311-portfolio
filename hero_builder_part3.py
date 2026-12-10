# A7: Hero Builder Part 3 -- Crash-Proof & Tested
# Name: Landon Beauchamp
# Date: 6/5/2024
#
# Expands oon what was learnt from A5 and A6, using assertions and tests
#
# Debug Note:
# I originally got a ZeroDivisionError when rounds was 0.
# I found the bug by testing a 0-round battle.
# I fixed it by using try/except ZeroDivisionError in average_damage().

import random

SAVE_FILE = "hero_save.txt"

# calculate and return damage dealt by a weapon
def roll_damage(weapon, bonus=0) :
    assert bonus >=0, "Bonus cant be negative" # negative bonus would be programming error
    base = random.randint(1,10)
    total= base + bonus
    message = f"{weapon} deals {base} + {bonus} bonus = {total} damage!"
    return total, message

# a hero earns xp when they fight, and can level up if they earn enough
def level_up(current_level, xp_earned=50) : 
    xp_needed = current_level * 100
    if xp_earned >= xp_needed:
        return current_level +1
    else:
        return current_level

# keep asking until user enters valid level from 1 to 20
def get_level():
    while True:
        try:
            level = int(input("Enter hero level (1-20): "))
            if not (1 <= level <= 20):
                raise ValueError
            return level
        except ValueError:
            print("Invalid level. Enter a whole number from 1 to 20.")

# keep asking until user enters valid number of rounds
def get_rounds():
    while True:
        try:
            rounds = int(input("Rounds fought (0 if the hero fled): "))
            if rounds < 0: 
                raise ValueError
            return rounds
        except ValueError:
            print("Invalid number of rounds. Enter a whole number 0 or greater.")

# exceptions are used for runtime problems, like dividing by zero
# assertions are used to catch programmer errors that shouldn't happen
def average_damage(total, rounds):
    assert total >= 0, "Total damage can't be negative"
    try:
        return total / rounds
    except ZeroDivisionError:
        return 0

# attempts to load hero data from a save file and safely handles errors
def load_hero (filename):
    try:
        with open(filename, "r") as file:
           line = file.readline().strip()
           parts = line.split(",")
        if len(parts) != 4:
            raise ValueError
    except FileNotFoundError:
        print("No saved hero found. Using a guest hero.")
        return None
    except ValueError:
        print("Save file is corrupted. Using a guest hero.")
        return None
    else:
        hero = {
            "name": parts[0],
            "role": parts [1]
        }
        return hero
    finally:
        print("Guild records check complete.")

# stimulate each battle round and track total damage
def run_battle(weapon, bonus, rounds): 
    total_damage = 0
    for round_num in range (1, rounds +1):
        damage, message = roll_damage(weapon, bonus)
        print(f"Round {round_num}: {message}")
        total_damage += damage
    return total_damage

# print a battle report with all the stats
def print_report(hero, level, rounds, total_damage,
                 avg_damage, new_level):
    print("\n===== BATTLE REPORT =====")
    print(f"Hero: {hero['name']} the {hero['role']}")
    print(f"Level: {level}")
    print(f"Rounds fought: {rounds}")
    print(f"Total damage: {total_damage}")
    print(f"Average damage per round: {avg_damage}")
    if new_level > level:
        print(f"LEVEL UP! {hero['name']} is now level {new_level}!")
    print("=========================")


# Tests
# i found a bug when testing a 0-round battle because the program
# attempted to divide by zero when calculating average damage.
# i discovered the problem by entering 0 rounds during testing.
# i fixed it by using try/except ZeroDivisionError so the function
# returns 0 instead of crashing
def test_average_damage_zero_rounds():
    assert average_damage(100, 0) == 0
def test_average_damage_negative_total():
    error_happened = False
    try:
        average_damage(-5, 2)
    except AssertionError:
        error_happened = True
    assert error_happened

def test_level_up_boundary():
    assert level_up(1, 100) == 2

# run all tests and print a message if they all pass
def run_tests():
    test_average_damage_zero_rounds()
    test_average_damage_negative_total()
    test_level_up_boundary()
    print("All tests passed!")

def main():
    run_tests()
    print("Welcome to Hero Builder Part 3: Battle Report!")
    hero = load_hero("hero_save.txt")
    if hero is None:
        hero = {
            "name": "Guest",
            "role": "Warrior"
        }
    level = get_level()
    rounds = get_rounds()
    bonus = level // 5
    total_damage = run_battle("Sword", bonus, rounds)
    avg_damage = average_damage(total_damage, rounds)
    xp_earned = total_damage * 10
    new_level = level_up(level, xp_earned)
    print_report(hero, level, rounds, total_damage, avg_damage, new_level)

main()