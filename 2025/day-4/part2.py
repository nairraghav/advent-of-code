def get_neighbors(coordinates, max_rows, max_cols):
    row, col = coordinates
    has_above = row > 0
    has_below = row < max_rows - 1
    has_right = col < max_cols - 1
    has_left = col > 0
    neighbors = list()
    
    if has_above:
        neighbors.append((row - 1, col))
        if has_left:
            neighbors.append((row - 1, col - 1))
        if has_right:
            neighbors.append((row - 1, col + 1))
    if has_below:
        neighbors.append((row + 1, col))
        if has_left:
            neighbors.append((row + 1, col - 1))
        if has_right:
            neighbors.append((row + 1, col + 1))

    if has_left:
        neighbors.append((row, col - 1))

    if has_right:
        neighbors.append((row, col + 1))

    return neighbors


def is_roll_blocked(neighbors, grid):
    max_allowed_blocking_rolls = 3
    if len(neighbors) < max_allowed_blocking_rolls:
        return False
    
    blocking_rolls = 0
    for neighbor_row, neighbor_col in neighbors:
        if grid[neighbor_row][neighbor_col] == "@":
            blocking_rolls += 1
    
    return blocking_rolls > max_allowed_blocking_rolls


running_sum = 0

with open("input.txt", "r") as puzzle_input:
    lines = puzzle_input.readlines()
    lines = [list(line.strip()) for line in lines]
    max_rows = len(lines)
    max_cols = len(lines[0])
    current_running_sum = 0

    while True:
        rolls_to_change = list()
        for row in range(len(lines)):
            for col in range(len(lines[row])):
                if lines[row][col] == "@":
                    if not is_roll_blocked(get_neighbors((row, col), max_rows, max_cols), lines):
                        current_running_sum += 1
                        rolls_to_change.append((row, col))
        
        for rolls_to_change_row, rolls_to_change_col in rolls_to_change:
            lines[rolls_to_change_row][rolls_to_change_col] = "x"
        running_sum += current_running_sum

        if current_running_sum == 0:
            break

        current_running_sum = 0

print(running_sum)