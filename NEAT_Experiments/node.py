from random import randint
from math import e

class Node(): #the default node object, hidden nodes
    def __init__(self, id):
        self.altered = False
        self.id = id
        self.input = 0
        self.output = 0
        self.type = 'h' #hidden
        self.av = randint(0,1000) #done like this to avoid floats, this can be imagined as 0,1 to 3dp

    def activation(self): # applies sigmoid activation function to the full value of self.input and returns it
        self.altered = False 
        return 1 / (1 + e**(self.av-self.input)) #sigmoid function with the activation value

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

    def activation(self): # returns a bool if the input is greater than its threshold
        self.activated = self.input >= self.av
        return self.input >= self.av
    
if __name__ =="__main__":
    print('debugger')