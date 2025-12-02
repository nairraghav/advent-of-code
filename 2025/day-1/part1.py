dial = 50
password = 0

with open("input.txt", "r") as puzzle_input:
    lines = puzzle_input.readlines()
    puzzle_input_list = [line.strip() for line in lines]
    
    
    for input_line in puzzle_input_list:
        direction = input_line[0]
        number_of_turns = int(input_line[1:])
        if direction == "L":
            dial -= number_of_turns
        else:
            dial += number_of_turns
        dial %= 100
        
        if dial == 0:
            password += 1

print(dial)
print(password)