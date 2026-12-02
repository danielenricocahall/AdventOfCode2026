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

def compute_maximum_total_distance(robot_program: str) -> int:
    starting_waypoint = WAYPOINTS[0]


if __name__ == "__main__":
    with open("puzzle.txt", "r") as f:
        robot_program = f.read()
    total_distance = compute_total_distance(robot_program)
    print(total_distance)




