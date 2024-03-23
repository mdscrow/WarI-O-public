from random import randint
from constants import *

class Connection():
    def __init__(self, inputNode, outputNode):
        self.input = inputNode
        self.output = outputNode
        self.weight = randint(MIN_WEIGHT,MAX_WEIGHT) / 1000
        self.enabled = False

    def weighInputs(self,unweightedInput): # takes an unweighted input and returns the weighted input as well as the ID of the node taking it
        return [unweightedInput * self.weight, self.output]
    
    def enable(self): #sets enabled to true, exists to let external classes enable the connections
        self.enabled = True

    def mutateWeight(self): # mutates the weight of the connection
        roll = randint(0,100)
        if roll <= 80:
            self.weight = self.weight * (randint(PERCENTAGE_MIN,PERCENTAGE_MAX) / 100)
        else:
            self.weight = randint(MIN_WEIGHT,MAX_WEIGHT) / 1000

    #--getters--#

    def isActive(self): #returns if enabled or not
        return self.enabled
    
    def getConnectedNodes(self):
        return [self.input, self.output]


    def getWeight(self):
        return self.weight
        
