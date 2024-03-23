from random import randint
from math import e
from constants import *

class Node(): #the default node object, hidden nodes
    def __init__(self, id):
        self.altered = False
        self.id = id
        self.input = 0
        self.output = 0
        self.type = 'h' #hidden
        self.av = randint(0,1000) / 1000 #done like this to avoid floats, this can be imagined as 0,1 to 3dp

    def activation(self): # applies sigmoid activation function to the full value of self.input and returns it
        self.altered = False 
        try:
            return 1 / (1 + e**(self.av-self.input)) #sigmoid function with the activation value
        except OverflowError:
            return 0 #an overflow error will happen if the number is too small to be represented as a floating point due to lack of precision, setting to 0 will be functionally the same and not crash
    def addInput(self,weightedInput): # recieves data from a connection
        self.input += weightedInput
        self.altered = True 

#--getters--#

    def getID(self):
        return self.id

    def getOutput(self):
        return self.output

    def getNodeType(self): 
        return self.type
#----#
        
class InputNode(Node): # input nodes
    def __init__(self, id):
        super().__init__(id)
        self.type = 'i' #input
        self.altered = False

    def activation(self): # prevents a typical activation function from occuring
        pass

    def sensor(self,sensed): # recieves the inputs from the game
        self.output = sensed


class OutputNode(Node): # output nodes
    def __init__(self, id):
        super().__init__(id)
        self.activated = False
        self.type = 'o' #output
        self.av = OUTPUT_THRESHOLD

    def activation(self): # returns a bool if the input is greater than its threshold
        self.activated = self.input >= self.av
        return self.input >= self.av
    