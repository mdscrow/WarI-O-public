class Connection():
    def __init__(self, inputNode, outputNode,innovation):
        self.input = inputNode
        self.output = outputNode
        self.innovation = innovation #innovation should only be set once enabled
        self.weight = 1
        self.enabled = False

    def getConnectedNodes(self):
        return [self.input, self.output]
    
    def setInnov(self):
        pass
        

