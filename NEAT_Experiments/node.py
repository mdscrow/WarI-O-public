from random import randint

class Node():
    def __init__(self, id):
        self.id = id
        self.type = 'h' #hidden
        self.av = randint(0,1000) #done like this to avoid floats, this can be imagined as 0,1 to 3dp

    def getID(self):
        return self.id

    def getNodeType(self):
        return self.type

class InputNode(Node):
    def __init__(self, id):
        super().__init__(id)
        self.type = 'i' #input


class OutputNode(Node):
    def __init__(self, id):
        super().__init__(id)
        self.type = 'o' #output
