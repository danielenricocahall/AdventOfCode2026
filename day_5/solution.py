import re
from functools import lru_cache
from itertools import combinations, product

# regex to remove square brackets
regex = re.compile(r"\[|\]")

def truncate_to_four_digits(func):
    def wrapper(screen_value: int, button: str):
        new_screen_value = func(screen_value, button)
        if len(str(new_screen_value)) > 4:
            return screen_value
        return new_screen_value
    return wrapper

@truncate_to_four_digits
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


def try_button_combinations(buttons: list, number_of_combinations: int):
    distinct_values = set()
    for n in range(1, number_of_combinations + 1):
        for button_combination in product(buttons, repeat=n):
            screen_value = 0
            for button in button_combination:
                screen_value = press_button(screen_value, button)
            distinct_values.add(screen_value)
    return distinct_values

def try_all_button_combinations(buttons: list, initial_screen_value: int):
    # these elves are unhinged
    to_explore = {initial_screen_value}
    distinct_values = set()
    while to_explore:
        screen_value = to_explore.pop()
        distinct_values.add(screen_value)
        for button in buttons:
            new_screen_value = press_button(screen_value, button)
            if new_screen_value not in distinct_values:
                to_explore.add(new_screen_value)
    print(distinct_values)
    return distinct_values


if __name__ == "__main__":
    with open("puzzle.txt") as f:
        buttons = f.read().split(" ")
    print(buttons)
    distinct_values = try_button_combinations(buttons, number_of_combinations=3)
    print(sorted(distinct_values))
    print(sum(distinct_values))
    all_distinct_values = try_all_button_combinations(buttons, 0)
    print(sum(all_distinct_values))


