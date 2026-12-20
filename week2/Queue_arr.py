""" Takes Input elements of Queue as in Array. """
class Queue:
    def __init__(self):
        self.queue = []

    def is_empty(self):
        return len(self.queue) == 0
    
    """ Inserts new element at the back of the queue. """
    
    def enqueue(self, data):
        self.queue.append(data)
        print(data, "inserted")

    """ Deletes the first element from the front of the queue. """

    def dequeue(self):
        if self.is_empty():
            print("Queue is empty")
            return
        
        remove = self.queue.pop(0)
        print("Element removed: ", remove)

    """ Returns the first element from the front of the queue. """

    def peek(self):
        if self.is_empty():
            print("Queue is empty")
            return
        
        return self.queue[0]
    
    """ Displays Queue is string representation of array. """
    
    def display(self):
        if self.is_empty():
            print("Queue is empty")
        else:
            print(self.queue)
