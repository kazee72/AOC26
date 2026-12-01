


def main():
    input: list[int] = get_input()

    three_most_common: list[int] = []
    three_least_common: list[int] = []

    for i in range(3):
        most_common: int = get_most_common(input)
        three_most_common.append(most_common)
        while most_common in input:
            input.remove(most_common)

    result_most_common: int = 1

    for num in three_most_common:
        result_most_common *= num



    for i in range(3):
        least_common: int = get_least_common(input)
        three_least_common.append(least_common)
        while least_common in input:
            input.remove(least_common)

    result_least_common: int = 1

    for num in three_least_common:
        result_least_common *= num

    print(f"solution most common: {result_most_common}")
    print(f"solution least common: {result_least_common}")



def get_most_common(input) -> int:

    current_most_common: int | None = None
    current_most_common_amount: int = 0

    unique_nums: list[int] = filter_duplicates(input)

    for num in unique_nums:
        num_count: int = input.count(num)

        if num_count > current_most_common_amount:
            current_most_common = num
            current_most_common_amount = num_count

    return current_most_common



def get_least_common(input) -> int:
    
    current_least_common: int | None = None
    current_least_common_amount: int = 1000

    unique_nums: list[int] = filter_duplicates(input)

    for num in unique_nums:
        num_count: int = input.count(num)

        if num_count < current_least_common_amount:
            current_least_common = num
            current_least_common_amount = num_count
        
    return current_least_common



def filter_duplicates(input) -> list[int]:

    filtered_list: list[int] = []

    for num in input:
        if not num in filtered_list:
            filtered_list.append(num)
    
    return filtered_list



def get_input() -> list[int]:
    input_list: list[int] = []

    with open("input.txt") as file:
        for line in file:
            input_list.append(int(line))

    return input_list



if __name__ == "__main__":
    main()