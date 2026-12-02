
SEQUENCE: list[str] = ["r", "o", "y", "g", "b", "v"]

def main():

    instructions: list[str] = get_input()
    
    total_distance_p1: int = get_total_distance(instructions)

    avilable_instructions: list[str] = SEQUENCE

    total_distance_p2: int = 0

    instruction_counts: dict[str, int] = {}

    for instruction in SEQUENCE:
        instruction_counts[instruction] = instructions.count(instruction)

    total_distance_p2 = (instruction_counts["r"] * 6) + (instruction_counts["o"] - 1)*6+5+(instruction_counts["y"] - 1)*6+5+(instruction_counts["g"] - 1)*6+5+(instruction_counts["b"] - 1)*6+5+(instruction_counts["v"] - 1)*6+5

    print(f"Total distance part1: {total_distance_p1}")

    print(f"Total distance part2: {total_distance_p2}")



def get_total_distance(instructions: list[str]) -> int:
    
    current_pos: str = "r"
    next_pos_num: int = None
    total_distance: int = 0

    for instruction in instructions:
        next_pos_num = SEQUENCE.index(instruction)
        current_pos_num: int = SEQUENCE.index(current_pos)

        if current_pos == instruction:
            total_distance += 6
        else:
            if next_pos_num - current_pos_num < 0:
                last_pos_num: int = SEQUENCE.index("v")
                distance_to_end: int = last_pos_num - current_pos_num
                total_distance += distance_to_end + next_pos_num + 1
            else:
                total_distance += next_pos_num - current_pos_num

        current_pos = instruction
    
    return total_distance



def get_input() -> list[str]:

    input_list: list[str] = []

    with open("input.txt") as file:
        for line in file:
            for instruction in line:
                input_list.append(instruction)

    return input_list







if __name__ == "__main__":
    main()