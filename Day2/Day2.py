class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class LinkedList:
    
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current_node = self.head
        while(current_node.next):
            current_node = current_node.next
        current_node.next = new_node
        new_node.prev = current_node
        self.tail = new_node

#######################################################################################################################################################

def part1(input,L):

    currentNode = L.head

    distance = 0
    for char in input:
        # always take one step, even if current char waypoint is correct
        currentNode = currentNode.next
        distance += 1
        while currentNode.data != char:
            currentNode = currentNode.next
            distance += 1

    print(distance)

#######################################################################################################################################################

def part2(input,L):


    longestOrder = 'rvbgyo'
    newInput = ''
    for char in longestOrder:
        newInput += char * input.count(char)

    currentNode = L.head
    
    distance = 0
    for char in newInput:
        # always take one step, even if current char waypoint is correct
        currentNode = currentNode.next
        distance += 1
        while currentNode.data != char:
            currentNode = currentNode.next
            distance += 1

    print(distance)

#######################################################################################################################################################

if __name__ == "__main__":
    with open('input.txt', 'r') as file:
        input = file.read()

    waypoints = 'roygbv'

    # create a doubly linked list to represent the waypoints
    L = LinkedList()
    for char in waypoints:
        L.append(char)

    # connect the tail and head of the linked list
    L.tail.next = L.head
    L.head.prev = L.tail

    part1(input,L)
    part2(input,L)