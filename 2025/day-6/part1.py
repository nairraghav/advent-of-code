from pprint import pprint

def get_lines_from_input_stripped():
    rows = list()
    with open("input.txt", "r") as puzzle_input:
        lines = puzzle_input.readlines()
        for line in lines[:-1]:
            line = line.strip()
            if line:
                rows.append([int(l) for l in line.split()])
    
        operations = lines[-1].split()
    return rows, operations



def calculate(rows, operations):
    result = rows[0]

    for row in rows[1:]:
        for index in range(len(row)):
            if operations[index] == "+":
                result[index] += row[index]
            elif operations[index] == "*":
                result[index] *= row[index]
            else:
                pass

    return result


def main():
    rows, operations = get_lines_from_input_stripped()

    result = calculate(rows, operations)

    pprint(result)

    running_sum = 0
    for row in result:
        running_sum += row
    
    print(running_sum)


if __name__ == "__main__":
    main()
