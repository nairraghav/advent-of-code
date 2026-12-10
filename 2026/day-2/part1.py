# set up linked list data structure for roygbv
class LinkedListNode:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

v = LinkedListNode("v")
b = LinkedListNode("b", v)
g = LinkedListNode("g", b)
y = LinkedListNode("y", g)
o = LinkedListNode("o", y)
r = LinkedListNode("r", o)
v.next = r

distance_traveled = 0
head = r

with open("input.txt", "r") as puzzle_input:
    lines = puzzle_input.readlines()
    puzzle_input_list = [line.strip() for line in lines]

    input_line = puzzle_input_list[0]

    for character in input_line:
        head = head.next
        distance_traveled += 1
        while character != head.value:
            head = head.next
            distance_traveled += 1
    print(distance_traveled)