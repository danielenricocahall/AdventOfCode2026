import re
from itertools import combinations, product

# regex to remove square brackets
regex = re.compile(r"\[|\]")


def press_button(screen_value: int, button: str):
    button = regex.sub("", button)
    if button.isdigit():
        if screen_value == 0:
            return int(button)
        return int(f"{screen_value}{button}")
    elif button.startswith("*"):
        operand = int(button[1:])
        return screen_value * operand
    elif button.startswith("/"):
        operand = int(button[1:])
        return screen_value // operand
    elif button == "oct":
         return int(oct(screen_value)[2:])
    elif button == "bksp":
        str_screen_value = str(screen_value)
        if len(str_screen_value) == 1:
            return 0
        return int(str_screen_value[:-1])
    elif "->" in button:
        map_left, map_right = button.split("->")
        str_screen_value = str(screen_value)
        str_screen_value = str_screen_value.replace(map_left, map_right)
        return int(str_screen_value)
    else:
        raise ValueError(f"Invalid button {button}")


def try_all_button_combinations(buttons: list, number_of_combinations: int):
    distinct_values = set()
    for n in range(1, number_of_combinations + 1):
        for button_combination in product(buttons, repeat=n):
            screen_value = 0
            print(f"Pressing button combination: {button_combination}")
            for button in button_combination:
                print(f"Pressing {button}, current screen value: {screen_value}")
                screen_value = press_button(screen_value, button)
            print(f"Final screen value: {screen_value}")
            distinct_values.add(screen_value)
    return distinct_values

if __name__ == "__main__":
    with open("puzzle.txt") as f:
        buttons = f.read().split(" ")
    print(buttons)
    distinct_values = try_all_button_combinations(buttons, number_of_combinations=3)
    print(sorted(distinct_values))
    print(sum(distinct_values))
