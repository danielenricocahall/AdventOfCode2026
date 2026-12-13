import threading
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
import sys
import math

print(f"GIL enabled: {sys._is_gil_enabled()}")  # False on python3.15t


def parse_light_connections(light_instructions: list[str]) -> dict[int, set[int]]:
    light_connections = defaultdict(set)
    for instruction in light_instructions:
        left, right = instruction.split("-")
        right = set(map(int, right.split(",")))
        left = int(left)
        light_connections[left] |= right
        for light in right:
            light_connections[light].add(left)
    return dict(light_connections)

def determine_center_of_grid(light_connections: dict[int, set[int]]) -> int:

    @lru_cache
    def distance_to_border(light_id: int):
        print(f"Evaluating {light_id}")
        visited.add(light_id)
        neighbors = [neighbor for neighbor in light_connections[light_id] if neighbor not in visited]
        if len(light_connections[light_id]) < 4 or not neighbors:
            return 1
        return 1 + min(map(distance_to_border, neighbors))

    @lru_cache
    def distance_to_border_not_recursive(light_id: int):
        #print(f"Evaluating {light_id} on threadId {threading.get_ident()}")
        visited = defaultdict(lambda: 10e9)
        original_light_id = light_id
        neighbors = [light_id]
        current_min_distance = math.inf
        current_path = []
        while neighbors:
            light_id = neighbors.pop()
            if light_id in current_path or visited[light_id] >= current_min_distance:
                continue
            connections = light_connections[light_id]
            current_path.append(light_id)
            if len(connections) < 4 or len(current_path) > current_min_distance:
                distance = len(current_path)
                current_min_distance = min(current_min_distance, distance)
                visited = {**visited, **{k: min(visited[k], distance) for k in current_path}}
                current_path = []
                neighbors.append(original_light_id)
                continue
            neighbors = [connected_light_id for connected_light_id in light_connections[light_id] if visited[connected_light_id] < current_min_distance]
        # how did this happen?
        current_min_distance = min(current_min_distance, len(current_path))
        return current_min_distance


    # filter out the corner and border cases
    candidates = {k: v for k,v in light_connections.items() if len(v) == 4}
    for candidate, candidate_connections in candidates.items():
        distances = list(map(distance_to_border_not_recursive, candidate_connections))
        print(f"Done with {candidate} - distances {distances}")
        if all((y == distances[0] for y in distances)):
            if distances[0] > 0:
                print(f"Candidate for center: {candidate}")





if __name__ == "__main__":
    with open("puzzle.txt") as f:
        light_instructions = list(map(str.strip, f.readlines()))
        print(light_instructions)
    light_connections = parse_light_connections(light_instructions)
    print(light_connections)
    determine_center_of_grid(light_connections)