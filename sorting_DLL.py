# Day 3
# Question / Problem Statement
# Write a method to sort a doubly linked list in ascending order.
# Use a simple sorting algorithm (Bubble Sort).
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None
class DoublyLinkedList:
    def __init__(self):
        self.head = None
# Adding node
    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node
        new_node.prev = temp
# Bubble sorting method
    def sort(self):
        if self.head is None:
            return
        swapped = True
        while swapped:
            swapped = False
            temp = self.head
            while temp.next:
                if temp.data > temp.next.data:
# swapping values
                    temp.data, temp.next.data = temp.next.data, temp.data
                    swapped = True
                temp = temp.next
# Displaying list
    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("null")
# Program Execution
dll = DoublyLinkedList()
dll.append(40)
dll.append(20)
dll.append(30)
dll.append(10)
print("Input List:")
dll.display()
dll.sort()
print("Sorted List:")
dll.display()