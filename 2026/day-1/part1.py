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
    # add negative since default implementation is min-heap
    heapq.heappush(heap, (-number_frequencies[number], number))

most_common_number = heapq.heappop(heap)[1]
second_most_common_number = heapq.heappop(heap)[1]
third_most_common_number = heapq.heappop(heap)[1]
tri_product = most_common_number * second_most_common_number * third_most_common_number

print(f"common numbers: {most_common_number}, {second_most_common_number}, {third_most_common_number}")
print(f"solution: {tri_product}")