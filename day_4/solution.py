UNKNOWN_COLOR = "?"

def identify_minimum_instructions(barcode: str) -> int:
    number_of_distinct_colors = len(set(barcode))
    if UNKNOWN_COLOR not in barcode:
        return len(set(barcode))
    if all(char == UNKNOWN_COLOR for char in barcode):
        return 1
    if UNKNOWN_COLOR in barcode and number_of_distinct_colors == 2:
        return 1
    return -1

if __name__ == "__main__":
    with open("puzzle_test.txt") as f:
        barcodes = list(map(str.strip, f.readlines()))
        print(barcodes)
    for barcode in barcodes:
        print(identify_minimum_instructions(barcode))
