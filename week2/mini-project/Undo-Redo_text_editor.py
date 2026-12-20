class Texteditor:
    def __init__(self):
        self.text=" "
        self.undo_stack = []
        self.redo_stack = []

    #Insert Text

    def write(self, new_text):

        self.undo_stack.append(self.text)

        self.text += new_text

        self.redo_stack.clear()

    #Undo operation

    def undo(self):
        if not self.undo_stack:
            print("Nothing to undo")
            return 
        
        self.redo_stack.append(self.text)

        self.text = self.undo_stack.pop()

    #Redo operation

    def redo(self):
        if not self.redo_stack:
            print("Nothing to redo")
            return 
        
        self.undo_stack.append(self.text)

        self.text = self.redo_stack.pop()

    def display(self):
        print("Current text: ", self.text)
