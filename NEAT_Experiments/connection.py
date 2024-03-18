from random import randint

class Connection():
    def __init__(self, inputNode, outputNode):
        self.input = inputNode
        self.output = outputNode
        self.weight = randint(0,1000) / 1000
        self.enabled = False

    def weighInputs(self,unweightedInput): # takes an unweighted input and returns the weighted input as well as the ID of the node taking it
        return [unweightedInput * self.weight, self.outputNode]
    
    #--getters--#

    def isActive(self): #returns if enabled or not
        return self.enabled
    
    def getConnectedNodes(self):
        return [self.input, self.output]

    def enable(self):
        self.enabled = True

    def getWeight(self):
        return self.weight
        

if __name__ =="__main__":
    print('debugging')