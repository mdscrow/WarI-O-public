from node import *
from connection import *


# in: 1,2,3,4,5,6
# out 7,8,9,10
# first hidden node would be 11

# connections will be a 2d list, for example, a -> b would be connections[a][b], b -> a would be connections[b][a]


class Genome():
    def __init__(self):
        self.previousOutputs = []
        self.eval = 0
        self.innovations = []
        self.nodeCount = 0
        self.innovationCount = 0
        self.ins = 6
        self.outs = 4
        self.newConnectionChance = 0.3
        self.newNodeChance = 0.03
        self.nodes = []
        self.connections = []

    def createNode(self, special=""):
        self.nodeCount += 1
        if special == "input":
            self.nodes.append(InputNode(self.nodeCount))
            self.formatConnections()
            self.fillConnections()
        elif special == "output":
            self.nodes.append(OutputNode(self.nodeCount))
            self.formatConnections()
            self.fillConnections()
        else: #change this to function properly like neat
            self.nodes.append(Node(self.nodeCount))
            actives = self.getActiveConnections()
            roll = randint(0, len(actives)-1)
            for connection in range(len(actives)):
                if connection == roll:
                    toRemove = actives[roll].getConnectedNodes()
            self.formatConnections()
            self.fillConnections()
            self.enableConnection(toRemove[0], self.nodeCount)
            self.enableConnection(self.nodeCount, toRemove[1])
            self.connections[toRemove[0]][toRemove[1]] = 0
        self.formatConnections()
        self.fillConnections()

    def initialize(self):
        for inNode in range(self.ins):
            self.createNode("input")
        for outNode in range(self.outs):
            self.createNode("output")

    def formatConnections(self):  # maintains the structure of the connections array
        while len(self.connections) < self.nodeCount:
            self.connections.append([])
        for giver in self.connections:
            while len(giver) < self.nodeCount:
                giver.append("-")

    def checkConnections(self, id):
        activeConnections = []
        for connection in self.connections[id]:
            try:
                if connection.isActive():
                    activeConnections.append(connection)
            except TypeError:
                pass
        return activeConnections

    def mutate(self, roll):
        if roll < (self.newConnectionChance + self.newNodeChance) * 1000:
            if roll < self.newNodeChance * 1000:
                if len(self.getActiveConnections) > 0:
                    self.createNode()
            else:
                deactivated = []
                for x in range(len(self.connections)):
                    for y in range(len(self.connections[0])):
                        if isinstance(self.connections[x][y],object):
                            if not self.connections[x][y].isActive():
                                deactivated.append([x,y])
                if len(deactivated) > 0:
                    roll = randint(0,len(deactivated)-1)
                    self.enableConnection(deactivated[roll][0],deactivated[roll][1])

                    

    def enableConnection(self, a, b):
        try:
            self.connections[a-1][b-1].enable()
            self.connections[b-1][a-1] = 0
        except AttributeError:
            print(f'connection {a} -> {b} not possible')

    def react(self):
        outputs = []
        changing = True
        cycleCounter = 0
        while changing:
            changes = 0
            if cycleCounter == 0:
                for nodeID in range(self.nodes):
                    self.nodes[nodeID].activation()
                    connectionsToFollow = self.checkConnections(nodeID)
                    for connection in connectionsToFollow:
                        inputCarryValues = connection.weighInputs(
                            nodeID.getOutput())
                        self.nodes[inputCarryValues[1]].addInput(
                            inputCarryValues[0])
            else:
                for nodeID in range(self.nodes):
                    if self.nodes[nodeID].wasAltered():
                        changes += 1
                        self.nodes[nodeID].activation()
                        connectionsToFollow = self.checkConnections(nodeID)
                        for connection in connectionsToFollow:
                            inputCarryValues = connection.weighInputs(
                                nodeID.getOutput())
                            self.nodes[inputCarryValues[1]].addInput(
                                inputCarryValues[0])

            cycleCounter += 1
            if cycleCounter >= 10 or changes == 0:
                changing = False

        # returning the outputs
        for node in self.nodes:
            if node.getNodeType() == "o":
                outputs.append(node.finalValue)

        # for i in range ins
        # check for enabled connections in connections
        # add output * weight to input of the connected node
        # do this feed forward for every node
        # repeat (excluding inputs) until a full run of updated inputs is completed with no changes
        # return the outputs

    def fillConnections(self):
        takers = []  # nodes that have incoming connections
        givers = []  # nodes that have outgoing connections
        for node in self.nodes:
            if node.getNodeType() != 'i':
                takers.append(node.getID())
            if node.getNodeType() != 'o':
                givers.append(node.getID())
        for giver in givers:
            for taker in takers:
                if giver == taker:
                    self.connections[giver-1][taker-1] = 0
                # stops it from overriding existing connections, the empty areas are strings (see formatConnections)
                elif isinstance(self.connections[giver-1][taker-1], str):
                    # -1 as id starts counting from 1
                    self.connections[giver-1][taker -
                                              1] = Connection(giver, taker)

    def getInnovations(self):
        return self.innovations

    def getWeightFromConnection(self, x, y):
        return self.connections[x][y].getWeight()

    def getAvgWeight(self):
        return self.avgWeight

    def getActiveConnections(self):
        activeConnections = []
        for x in self.connections:
            for y in x:
                if isinstance(y, Connection):
                    if y.isActive():
                        activeConnections.append(y)
        return activeConnections

    def getEval(self):
        return self.eval

    def addInnovation(self, number):
        self.innovations.append(number)


a = Genome()
a.initialize()
a.formatConnections()
a.fillConnections()
a.enableConnection(1, 7)
a.createNode()
a.createNode()
a.createNode()
a.enableConnection(11, 11)

print(a.connections[11][11].isActive())
