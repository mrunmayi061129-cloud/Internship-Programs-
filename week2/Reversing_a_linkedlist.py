""" Takes data and next address of the nodes. """
class Node:
    def __init__(self,data):
        self.data = data 
        self.next = None

class Linkedlist:
    def __init__(self):
        self.head = None

    """ Inserts new node at given index. """

    def insert(self, data,index):
        if index < 0:
            print("Invalid index")
            return
        
        new_node = Node(data)

        if index == 0:
            new_node.next = self.head
            self.head = new_node
            return
        
        if index > 0:
            position = index
            current = self.head

            while position > 1:
                current =  current.next
                position = position - 1

            if current is None:
                print("Index out of range")
                return
            
            prev_node = current
            next_node = current.next

            prev_node.next = new_node
            new_node.next = next_node
    
    """ Dsiplays the linkedlist in string format."""

    def display(self):
        current  = self.head

        while current:
            print(current.data, end="->")
            current = current.next

        print(None)

    """ Reverses the linked list using stack method"""

    def reverse(self):
        stack = []
        current  = self.head

        if self.head is None:
            print("List is empty")
            return
        
        while current:
            stack.append(current)
            current = current.next

        self.head  = stack.pop() # removes and return the top element
        current = self.head

        while stack:
            current.next = stack.pop() 
            current = current.next

        current.next = None
