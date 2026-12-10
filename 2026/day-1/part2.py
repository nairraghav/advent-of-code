import heapq
number_frequencies = dict()
heap = list()

with open("input.txt", "r") as puzzle_input:
    lines = puzzle_input.readlines()
    puzzle_input_list = [line.strip() for line in lines]

    for input_line in puzzle_input_list:
        number = int(input_line)
        number_frequencies[number] = number_frequencies.get(number, 0) + 1

for number in number_frequencies:
    # keep normal since it's minheap by default
    heapq.heappush(heap, (number_frequencies[number], number))

least_common_number = heapq.heappop(heap)[1]
second_least_common_number = heapq.heappop(heap)[1]
third_least_common_number = heapq.heappop(heap)[1]
tri_product = least_common_number * second_least_common_number * third_least_common_number

print(f"least common numbers: {least_common_number}, {second_least_common_number}, {third_least_common_number}")
print(f"solution: {tri_product}")