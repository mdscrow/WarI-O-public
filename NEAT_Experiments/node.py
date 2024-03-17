from random import randint
from math import e

class Node():
    def __init__(self, id):
        self.altered = False
        self.id = id
        self.input = 0
        self.output = 0
        self.type = 'h' #hidden
        self.av = randint(0,1000) #done like this to avoid floats, this can be imagined as 0,1 to 3dp

    def getID(self):
        return self.id

    def getOutput(self):
        return self.output

    def addInput(self,weightedInput):
        self.input += weightedInput
        self.altered = True

    def getNodeType(self):
        return self.type

    def Activation(self):
        self.altered = False
        return 1 / (1 + e**(self.av-self.input)) #sigmoid function with the activation value

class InputNode(Node):
    def __init__(self, id):
        super().__init__(id)
        self.type = 'i' #input
        self.altered = False

    def Activation(self):
        pass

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
    
    def finalValue(self):
        return self.Activation