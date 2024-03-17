class Connection():
    def __init__(self, inputNode, outputNode):
        self.input = inputNode
        self.output = outputNode
        self.weight = 1
        self.enabled = False

    def getConnectedNodes(self):
        return [self.input, self.output]
    
    def setInnov(self):
        pass
        

