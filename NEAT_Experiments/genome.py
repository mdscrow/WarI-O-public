from node import *
from connection import *



# in: 1,2,3,4,5,6
# out 7,8,9,10
# first hidden node would be 11

# connections will be a 2d list, for example, a -> b would be connections[a][b], b -> a would be connections[b][a]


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
        self.formatConnections()
        self.fillConnections()

    def initialize(self):
        for inNode in range(self.ins):
            self.createNode("input")
        for outNode in range(self.outs):
            self.createNode("output")

    def bubbleSortNodes(self): # keeping this just in case just to be safe for the future but it should really never be needed
        sorting = True
        while sorting:
            sorting = False
            for node in range(self.nodeCount):
                try:
                    if self.nodes[node].getID() > self.nodes[node+1].getID():
                        nodeTemp = self.nodes[node]
                        self.nodes[node] = self.nodes[node+1]
                        self.nodes[node+1] = nodeTemp
                        sorting = True #continues the loop if any changes are made this cycle
                except IndexError: # should catch the error from the last node not having a following node
                    pass

    def formatConnections(self): # maintains the structure of the connections array
        while len(self.connections) < self.nodeCount:
            self.connections.append([])
        for giver in self.connections:
            while len(giver) < self.nodeCount:
                giver.append("-")

    def fillConnections(self):
        takers = [] #nodes that have incoming connections
        givers = [] #nodes that have outgoing connections
        for node in self.nodes:
            if node.getNodeType() != 'i':
                takers.append(node.getID())
            if node.getNodeType() != 'o':
                givers.append(node.getID())
        for giver in givers:
            for taker in takers:
                if  isinstance(self.connections[giver-1][taker-1], str): # stops it from overriding existing connections, the empty areas are strings (see formatConnections)
                    self.connections[giver-1][taker-1] = Connection(giver,taker,self.innovationCount) #-1 as id starts counting from 1
                    self.connections[taker-1][giver-1] = 0 # stops two way connections



a = Genome()
a.initialize()
a.formatConnections()
a.fillConnections()
print(a.connections)