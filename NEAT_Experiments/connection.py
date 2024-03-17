from random import randint

class Connection():
    def __init__(self, inputNode, outputNode):
        self.input = inputNode
        self.output = outputNode
        self.weight = randint(0,1000) / 1000
        self.enabled = False

    def isActive(self):
        return self.enabled

    def weighInputs(self,unweightedInput):
        return [unweightedInput * self.weight, self.outputNode] # returns the new input and the node it goes to

    def getConnectedNodes(self):
        return [self.input, self.output]
    
    def setInnov(self):
        pass

    def enable(self):
        self.enabled = True

    def getWeight(self):
        return self.weight
        

