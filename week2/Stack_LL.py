""" Inputs node data and next node address."""
class Node:
    def __init__(self,data):
        self.data = data 
        self.next = None

class Stack:
    def __init__(self):
        self.top = None

    def is_empty(self):
        return self.top is None
    
    """ Pushes/Inserts new node onto the stack. """    

    def push(self, data):
        new_node = Node(data)

        new_node.next = self.top
        self.top = new_node

    """ Pops/Removes the top elements from the stack."""

    def pop(self):
        if self.is_empty():
            print("Stack is empty")
            return
        
        remove = self.top.data
        self.top = self.top.next

        return remove
    
    """ Returns the top value of the stack. """

    def peek(self):
        if self.is_empty():
            print("Stack is empty")
            return
        
        return self.top.data
    
    """ Displays string representation of Stack. """
    
    def display(self):
        if self.is_empty():
            print("Stack is empty")
            return
        
        current  = self.top
        while current:
            print(current.data)
            current = current.next
