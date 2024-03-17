from random import randint

class Node():
    def __init__(self, id):
        self.id = id
        self.type = 'h' #hidden
        self.av = randint(0,1000) / 1000 

    def getNodeType(self):
        return self.type

class InputNode(Node):
    def __init__(self, id):
        super().__init__(id)
        self.type = 'i'


class OutputNode(Node):
    def __init__(self, id):
        super().__init__(id)
        self.type = 'o'
