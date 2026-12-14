IS = " is "
IS_AT = f"{IS}at "
IS_BETWEEN = f"{IS}between "
FROM = " from "
AND = " and "



def get_destination_location_instruction(location_instructions: list[str], destination: str):
    i, destination_location_instruction = next((i, instruction) for i, instruction in enumerate(location_instructions) if destination in instruction)
    return i, destination_location_instruction

def get_shovel_location_instruction(location_instructions: list[str]):
    return get_destination_location_instruction(location_instructions, "SHOVEL")

def get_X_location_instruction(location_instructions: list[str]):
    return get_destination_location_instruction(location_instructions, "X")

def parse_instruction(location_instruction: str):
    if IS_AT in location_instruction:
        location_instruction = location_instruction.split(IS_AT)
        return location_instruction[0], tuple(map(int, location_instruction[1].split(",")))
    if IS_BETWEEN in location_instruction:
        target_location, betweens = location_instruction.split(IS_BETWEEN)
        betweens = tuple(betweens.split(AND))
        return target_location, betweens
    if FROM in location_instruction:
        to, from_ = location_instruction.split(FROM)
        to, directions = to.split(IS)
        directions = tuple(map(int, directions.split(",")))
        return to, directions, from_

def parse_instructions(location_instructions: list[str]):
    location_to_coordinates = dict()
    location_betweens = dict()
    location_directions = []
    for location_instruction in location_instructions:
        results = parse_instruction(location_instruction)
        if len(results) == 2:
            if IS_BETWEEN in location_instruction:
                target_location, betweens = results[0], results[1]
                location_betweens[target_location] = betweens
            if IS_AT in location_instruction:
                location, coordinates = results[0], results[1]
                location_to_coordinates[location] = coordinates
        else:
            to, directions, from_ = results
            location_directions.append((to, directions, from_))
    return location_to_coordinates, location_betweens, location_directions


def resolve_ambiguous_points(point: str,
                             location_to_coordinates: dict[str, tuple[int, int]],
                             location_betweens: dict[str, tuple[str, str]],
                             location_directions: list[tuple[str, tuple[int, int], str]]) -> tuple[int, int]:
    if point in location_to_coordinates:
        return location_to_coordinates[point]
    elif point in location_betweens:
        between_start, between_end = location_betweens[point]
        resolved_between_start = resolve_ambiguous_points(between_start, location_to_coordinates, location_betweens, location_directions)
        resolved_between_end = resolve_ambiguous_points(between_end, location_to_coordinates, location_betweens, location_directions)
        return compute_halfway_point(resolved_between_start, resolved_between_end)
    else:
        directions = next((x for x in location_directions if x[0] == point), None)
        if directions is None:
            return None
        _, directions, from_ = directions
        resolved_from = resolve_ambiguous_points(from_, location_to_coordinates, location_betweens, location_directions)
        return resolved_from[0] + directions[0], resolved_from[1] + directions[1]



def compute_halfway_point(point_a: tuple[int, int], point_b: tuple[int, int]):
    """
    Computes the half way point of the given two points.
    :param point_a:
    :param point_b:
    :return:
    """
    x_a, y_a = point_a
    x_b, y_b = point_b
    x_diff = x_b - x_a
    y_diff = y_b - y_a
    return x_a + x_diff // 2, y_a + y_diff // 2

if __name__ == "__main__":
    with open("puzzle.txt") as f:
        location_instructions = list(map(str.strip, f.readlines()))
        i, shovel_location_instruction = get_shovel_location_instruction(location_instructions)
        j, x_location_instruction = get_X_location_instruction(location_instructions)
        location_instructions.pop(i)
        location_to_coordinates, location_betweens, location_directions = \
            parse_instructions(location_instructions)
        shovel_location = parse_instruction(shovel_location_instruction)
        x_location = parse_instruction(x_location_instruction)
        print(x_location)
        if len(shovel_location) == 2:
            point_a, point_b = shovel_location[1]
            point_a = resolve_ambiguous_points(point_a, location_to_coordinates, location_betweens, location_directions)
            point_b = resolve_ambiguous_points(point_b, location_to_coordinates, location_betweens, location_directions)
            print(compute_halfway_point(point_a, point_b))
        else:
            print(shovel_location)
            _, directions, from_ = shovel_location
            other_location_coordinates = resolve_ambiguous_points(from_, location_to_coordinates, location_betweens, location_directions)
            shovel_location_coordinates = other_location_coordinates[0] + directions[0], other_location_coordinates[1] + directions[1]
            print(shovel_location_coordinates)
        known_position, (x, other) = x_location
        point_a = resolve_ambiguous_points(known_position, location_to_coordinates, location_betweens, location_directions)









