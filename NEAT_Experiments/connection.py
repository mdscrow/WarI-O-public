class Connection():
    def __init__(self, inputNode, outputNode):
        self.input = inputNode
        self.output = outputNode
        self.innovation = 0 #innovation should only be set once enabled
        self.weight = 1
        self.enabled = False
