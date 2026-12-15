
def apply_algorithm(seed: str, required_length: int):
    i, n = 0, 1
    while len(seed) < required_length:
        letters = seed[i:i+n]
        letters = letters[::-1]
        seed = f"{seed}{letters}"
        n += 1
        i += 1
    return seed



if __name__ == "__main__":
    with open("./puzzle.txt", "r") as f:
        seed = f.readline().strip()
        password_start = int(f.readline().strip())
        password_length = int(f.readline().strip())
    seed_after_algorithm = apply_algorithm(seed, password_start + password_length)
    print(seed_after_algorithm[password_start - 1:password_start + password_length - 1])