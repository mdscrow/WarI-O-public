class Connection():
    def __init__(self, inputNode, outputNode, weight, innovation):
        self.input = inputNode
        self.output = outputNode
        self.innovation = innovation
        self.weight = weight
        self.enabled = False
