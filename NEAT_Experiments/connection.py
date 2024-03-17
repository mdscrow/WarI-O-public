from random import randint

class Connection():
    def __init__(self, inputNode, outputNode):
        self.input = inputNode
        self.output = outputNode
        self.weight = randint(0,1000) / 1000
        self.enabled = False

    def weighInputs(self,unweightedInput):
        return unweightedInput * self.weight

    def getConnectedNodes(self):
        return [self.input, self.output]
    
    def setInnov(self):
        pass

    def getWeight(self):
        return self.weight
        

