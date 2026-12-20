""" Inputs Data and address of next node given by the user."""

class Node:
    def __init__(self,data):
        self.data = data 
        self.next_node = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def is_empty(self):
        return self.head == None
        
    """ Inserts Element at given index position."""
    
    def insert(self, data, index):
         
        if index < 0:
            print("Invalid index")
            return
        new_node = Node(data)

        if index == 0:
            new_node.next_node = self.head
            self.head = new_node
            return

        if index > 0:
            position = index
            current = self.head

            while position > 1:
                current =  current.next_node
                position = position - 1

            if current is None:
                print("Index out of range")
                return
            
            prev_node = current
            next_node = current.next_node

            prev_node.next_node = new_node
            new_node.next_node = next_node

        
        if current is None:
            print("Index out of range")
            return
            
    """ Removes/Deletes the element given by data/key."""

    def remove(self,key):
        current = self.head
        previous = None
        found = False
       
        while current and not found:
            if current.data == key and current == self.head:
               found = True
               self.head = current.next_node 
            elif current.data == key:
                found = True
                previous.next_node = current.next_node
            else:
                previous = current 
                current = current.next_node

        return current 

    """ Searches element desired by the user based on data."""

    def search(self, key):
        current = self.head
        while current:
            if current.data == key:
                return current 
            else:
                current = current.next_node
                
        print("element not in the list")
        return None
        
    """ Displays the elements in String presentation in the output."""

    def display(self):
        current = self.head
        while current is not None:
            print(current.data, end="->")
            current = current.next_node

        print(None)
