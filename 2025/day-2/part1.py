def is_invalid_id(number):
    number = str(number)
    if len(number) % 2 == 1:
        return False
    mid_length = len(number) // 2
    return number[:mid_length] == number[mid_length:]

running_sum = 0

with open("input.txt", "r") as puzzle_input:
    lines = puzzle_input.readlines()

    for line in lines:
        line = line.strip()
        number_ranges = line.split(",")
        print(number_ranges)
        for numbers in number_ranges:
            print(numbers)
            start, finish = numbers.split("-")
            start = int(start)
            finish = int(finish)
            for number in range(start, finish + 1):
                is_invalid = is_invalid_id(number)
                if is_invalid:
                    print(number, is_invalid)
                    running_sum += number

print(running_sum)
