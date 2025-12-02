dial = 50
password = 0

with open("input.txt", "r") as puzzle_input:
    lines = puzzle_input.readlines()
    puzzle_input_list = [line.strip() for line in lines]

    for input_line in puzzle_input_list:
        direction = input_line[0]
        number_of_turns = int(input_line[1:])
        """
        print(f"At {dial}, turning {direction} for {number_of_turns}")
        if direction == "L":
            if number_of_turns > dial + 1:
                password += (number_of_turns - dial) // 100 + 1
                print(f"Adding {(number_of_turns - dial) // 100 + 1} clicks, password is {password}")
                if dial == 0:
                    password -= 1
                    print(f"Removing 1 click, accouting for double")
            dial -= number_of_turns
        else:
            if dial != 0 and number_of_turns > (100 - dial + 1):
                password += (number_of_turns - (100 - dial)) // 100 + 1
                print(f"Adding {(number_of_turns - (100 - dial)) // 100 + 1} clicks, password is {password}")
                if dial == 0:
                    password -= 1
                    print(f"Removing 1 click, accouting for double")
            dial += number_of_turns

        dial %= 100
        if dial == 0:
            password += 1
            print(f"At 0, adding 1 click, password is {password}")
        """
        for _ in range(number_of_turns):
            if direction == "L":
                dial -= 1
            else:
                dial += 1
            dial %= 100
            if dial == 0:
                password += 1

print(dial)
print(password)