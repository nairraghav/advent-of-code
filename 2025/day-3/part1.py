import heapq 
running_sum = 0

with open("input.txt", "r") as puzzle_input:
    lines = puzzle_input.readlines()

    for line in lines:
        line = line.strip()
        heap = []
        
        # we stop before last because it doesn't help if the last is the greatest
        # since it will be single digit
        for index, number in enumerate(line[:-1]):
            number = int(number)
            heapq.heappush(heap, (-number, index))
        
        # first number is always greatest in the heap
        first_number, first_index = heapq.heappop(heap)
        first_number *= -1
        second_number = None
        second_index = None
        # we only need to go until the heap is empty or until we find initial second number
        while heap and second_number is None:
            potential_second_number, potential_second_index = heapq.heappop(heap)
            if potential_second_index > first_index:
                second_number = potential_second_number * -1
                second_index = potential_second_index
        # need to check if the last number is still bigger since we never heaped it
        if second_number is not None and int(line[-1]) > second_number:
            second_number = int(line[-1])
            second_index = len(line) - 1
        # it's possible that our first number is the 2nd to last number, so second number could be None
        elif second_number is None:
            second_number = int(line[-1])
            second_index = len(line) - 1
        # just syntax
        else:
            pass

        running_sum += int(str(first_number) + str(second_number))

    
print(running_sum)