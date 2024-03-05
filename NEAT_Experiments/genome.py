from node import *

a = 2
b = 4
c = 3
d = 6
e = 1
f = 5


# in: 1,2,3,4,5,6
# out 7,8,9,10


class Genome():
    def __init__(self):
        self.nodeCount = 0
        self.innovationCount = 0
        self.ins = 6
        self.outs = 4
        self.newConnectionChance = 0.3
        self.newNodeChanced = 0.03
        self.nodes = []
        self.connections = []

    def createNode(self, special=""):
        self.nodeCount += 1
        if special == "input":
            self.nodes.append(InputNode(self.nodeCount))
        elif special == "output":
            self.nodes.append(OutputNode(self.nodeCount))
        else:
            self.nodes.append(Node(self.nodeCount))

    def initialize(self):
        for inNode in range(self.ins):
            self.createNode("input")
        for outNode in range(self.outs):
            self.createNode("output")
