from random import randint
from math import e

class Node():
    def __init__(self, id):
        self.id = id
        self.type = 'h' #hidden
        self.av = randint(0,1000) #done like this to avoid floats, this can be imagined as 0,1 to 3dp

    def getID(self):
        return self.id

    def getNodeType(self):
        return self.type

    def Activation(self,inputVal):
        return 1 / (1 + e**(self.av-inputVal)) #sigmoid function with the activation value

class InputNode(Node):
    def __init__(self, id):
        super().__init__(id)
        self.type = 'i' #input

    def sensor(self):
        self.output = 0


class OutputNode(Node):
    def __init__(self, id):
        super().__init__(id)
        self.activated = False
        self.type = 'o' #output

    def isActivated(self):
        return self.activated

    def Activation(self, inputVal):
        self.activated = inputVal >= self.av
        return inputVal >= self.av