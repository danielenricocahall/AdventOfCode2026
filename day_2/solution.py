from collections import Counter
from itertools import product

WAYPOINTS = "roygbv"


def compute_distance_between_waypoints(starting_waypoint: str, destination_waypoint: str) -> int:
    if starting_waypoint == destination_waypoint:
        return len(WAYPOINTS)
    distance = WAYPOINTS.index(destination_waypoint) - WAYPOINTS.index(starting_waypoint)
    if distance <= 0:
        # the next waypoint color occurs at or before this e.g., `v` -> `b`, `b` -> `b` but we need to go
        # to the next occurrence in the infiinite sequence
        return len(WAYPOINTS) + distance
    return distance

def compute_total_distance(robot_program: str) -> int:
    """
    >>> compute_total_distance("obbvb")
    16
    >>> compute_total_distance("roygbv")
    11
    >>> compute_total_distance("vbgyor")
    30
    >>> compute_total_distance("vvvvvv")
    35
    """
    starting_waypoint = WAYPOINTS[0]
    total_distance = 0
    for destination_waypoint in robot_program:
        distance = compute_distance_between_waypoints(starting_waypoint, destination_waypoint)
        starting_waypoint = destination_waypoint
        total_distance += distance
    return total_distance

def compute_maximum_possible_distance(robot_program: str) -> int:
    """
    >>> compute_maximum_possible_distance("rybryb")
    32
    >>> compute_maximum_possible_distance("vrvbvg")
    33
    >>> compute_maximum_possible_distance("groovyyoyo")
    55
    >>> compute_maximum_possible_distance("roygbvroygbvroygbv")
    103
    """
    current_waypoint = WAYPOINTS[0]
    counter = Counter(robot_program)
    total_max_distance = 0
    from collections import defaultdict
    waypoint_combos = defaultdict(dict)
    for wp1, wp2 in product(WAYPOINTS, WAYPOINTS):
        waypoint_combos[wp1][wp2] = compute_distance_between_waypoints(wp1, wp2)
    while counter:
        distances_at_current_waypoint = waypoint_combos[current_waypoint]
        eligible_waypoints = [(k, v) for k, v in distances_at_current_waypoint.items() if k in counter]
        next_waypoint, distance = max(eligible_waypoints, key=lambda x: x[1])
        counter[next_waypoint] -= 1
        if counter[next_waypoint] == 0:
            counter.pop(next_waypoint)
        total_max_distance += distance
        current_waypoint = next_waypoint
    return total_max_distance






if __name__ == "__main__":
    with open("puzzle.txt", "r") as f:
        robot_program = f.read()
    total_distance = compute_total_distance(robot_program)
    maximum_possible_distance = compute_maximum_possible_distance(robot_program)
    print(total_distance)
    print(maximum_possible_distance)




