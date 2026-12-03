import math

TREE = "#"

def gather_tree_positions(forest_map: list[str]) -> list[tuple[int, int]]:
    trees = []
    for i, row in enumerate(forest_map):
        for j, col in enumerate(row):
            if col == TREE:
                trees.append((i, j))
    return trees

def count_squares(tree_positions: list[tuple[int, int]],
                  forest_map: list[str],
                  account_for_rotations: bool = False) -> int:
    current_tree, *forest = tree_positions
    max_rows = len(forest_map)
    max_cols = len(forest_map[0])
    squares = []
    while forest:
        current_row, current_col = current_tree
        n = 1
        while current_row + n < max_rows and current_col + n < max_cols:
            required_tree_positions = {(current_row + n, current_col),
                              (current_row, current_col + n),
                              (current_row + n, current_col + n)}
            if account_for_rotations:
                ...
            if required_tree_positions <= set(forest):
                squares.append([current_tree, *required_tree_positions])
            n += 1
        current_tree, *forest = forest
    return len(squares)

def get_angle(p1, p2) -> float:
  dx = p2[1] - p1[1]
  dy = p2[0] - p1[0]
  radians = math.atan2(dy, dx)
  degrees = math.degrees(radians)
  return degrees


if __name__ == "__main__":
    with open("puzzle.txt", "r") as f:
        forest_map = list(map(str.strip, f.readlines()))
    trees = gather_tree_positions(forest_map)
    squares = count_squares(trees, forest_map)
    print(squares)