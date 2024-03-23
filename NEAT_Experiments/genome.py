from node import *
from connection import *
from player import *

# in: 1,2,3,4,5,6
# out 7,8,9,10
# first hidden node would be 11

# connections will be a 2d list, for example, a -> b would be connections[a][b], b -> a would be connections[b][a]


class Genome():
    def __init__(self, inheret = None):
        self.previousOutputs = []
        self.eval = 0
        self.innovations = []
        self.innovationCount = 0
        self.ins = 350
        self.outs = 6
        self.newConnectionChance = 0.3
        self.newNodeChance = 0.03
        self.nodes = []
        self.connections = []
        if inheret:
            self.nodes = inheret[0]
            self.connections = inheret[1]
        else:
            self.player = Player()
            self.initialize()

    def stopPlayer(self):
        self.player.stop()

    def createPlayer(self):
        self.player = Player()

    def createNode(self, special=""): # creates a node, special determines an input or ouput node otherwise just creates a hidden node
        if special == "input":
            self.nodes.append(InputNode(len(self.nodes)+1))
            self.formatConnections()
            self.fillConnections()
        elif special == "output":
            self.nodes.append(OutputNode(len(self.nodes)+1))
            self.formatConnections()
            self.fillConnections()
        else: #change this to function properly like neat
            self.nodes.append(Node(len(self.nodes) + 1))
            actives = self.getActiveConnections()
            roll = randint(0, len(actives)-1)
            for connection in range(len(actives)):
                if connection == roll:
                    toRemove = actives[roll].getConnectedNodes()
            self.formatConnections()
            self.fillConnections()
            self.enableConnection(toRemove[0]-1, len(self.nodes))
            self.enableConnection(len(self.nodes), toRemove[1]-1) 
            self.connections[toRemove[0]-1][toRemove[1]-1] = 0
        self.formatConnections()
        self.fillConnections()

    def initialize(self): # creates the initial input an output nodes
        for inNode in range(self.ins):
            self.createNode("input")
        for outNode in range(self.outs):
            self.createNode("output")

    def formatConnections(self):  # maintains the structure of the connections array, uses "-" to fill non-existant connections and creates an empty list full of blank spaces for every node
        while len(self.connections) < len(self.nodes):
            self.connections.append([])
        for giver in range(len(self.connections)):
            while len(self.connections[giver]) < len(self.nodes):
                self.connections[giver].append("-")

    def checkConnections(self, id): # given a node ID, returns a list of every active outgoing connection from that node
        activeConnections = []
        for connection in self.connections[id-1]:
            try:
                if connection.isActive():
                    activeConnections.append(connection)
            except AttributeError:
                #print('expected error, attempted check of non connection object')
                pass
        return activeConnections

    def mutate(self, roll): #given a roll from brain, calls either enableConnection, createNode or nothing. Also makes sure not to generate any new connections or nodes if its impossible to do so 
        if roll < (self.newConnectionChance + self.newNodeChance) * 1000:
            if roll < self.newNodeChance * 1000:
                if len(self.getActiveConnections()) > 0:
                    self.createNode()
            else:
                deactivated = []
                for x in range(len(self.connections)):
                    for y in range(len(self.connections[0])):
                        if isinstance(self.connections[x][y],Connection):
                            if not self.connections[x][y].isActive():
                                deactivated.append([x,y])
                if len(deactivated) > 0:
                    roll = randint(0,len(deactivated)-1)
                    self.enableConnection(deactivated[roll][0]+1,deactivated[roll][1]+1)
        else:
            for x in range(len(self.connections)):
                for y in range(len(self.connections[0])):
                    if isinstance(self.connections[x][y],Connection):
                         self.connections[x][y].mutateWeight()
            

    def play(self,frames): # inputs into the game until done then returns evaluation data
        sensorData = self.player.advanceFrame() #initial tick
        self.updateInputNodes(sensorData)
        newInput = self.react()
        self.player.advanceFrame(newInput)
        if frames <= 0:
            evalData = self.player.returnEvalData()
            return evalData
        else:
            return self.play(frames-1)

    def updateInputNodes(self,data):
        for i in range(self.ins):
            self.nodes[i].sensor(data[i])

    def passData(self):
        return [self.nodes.copy(),self.connections.copy()]


    def enableConnection(self, a, b): # given an giver (a) and a taker(b) enables the connection between the two, also disables the inverse connection
        try:
            self.connections[a-1][b-1].enable()
            self.connections[b-1][a-1] = 0
        except AttributeError: # catches the error if this is an invalid connection and prints a message to console
            print(f'connection failed: connection {a} -> {b} not possible')
        except IndexError:
            pass

    def react(self): # handles the math and calculations from node to node, then returns the output
        outputs = []
        changing = True
        cycleCounter = 0
        while changing:
            changes = 0
            # does this on the first (foundation) loop
            if cycleCounter == 0:           
                for nodeID in range(len(self.nodes)):
                    self.nodes[nodeID].activation()
                    connectionsToFollow = self.checkConnections(nodeID)
                    for connection in connectionsToFollow:
                        inputCarryValues = connection.weighInputs(
                            self.nodes[nodeID].getOutput())
                        try:
                            self.nodes[inputCarryValues[1]-1].addInput(inputCarryValues[0])
                        except:
                            pass
        

             # does this for all the subsequent (reinforcement) loops            
            else:                          
                for nodeID in range(len(self.nodes)): 
                    if self.nodes[nodeID].wasAltered():
                        changes += 1
                        self.nodes[nodeID].activation()
                        connectionsToFollow = self.checkConnections(nodeID)
                        for connection in connectionsToFollow:
                            inputCarryValues = connection.weighInputs(
                                self.nodes[nodeID].getOutput())
                            self.nodes[inputCarryValues[1]].addInput(
                                inputCarryValues[0])
            #counts the cycles and ends the loop
            cycleCounter += 1
            if cycleCounter >= 10 or changes == 0:
                changing = False
        # returns the outputs
        for node in self.nodes:
            if node.getNodeType() == "o":
                outputs.append(node.activation())
        return outputs

    def fillConnections(self): # creates every possible connection in a deactivated state, does not override already existing connections, marks permenantly invalid connections as 0
        takers = []  # nodes that have incoming connections
        givers = []  # nodes that have outgoing connections
        for node in self.nodes:
            if node.getNodeType() != 'i':
                takers.append(node.getID())
            if node.getNodeType() != 'o':
                givers.append(node.getID())
        for giver in givers:
            for taker in takers:
                if giver == taker: #invalidates self -> self connections
                    self.connections[giver-1][taker-1] = 0
                # stops it from overriding existing connections, the empty areas are strings (see formatConnections)
                elif isinstance(self.connections[giver-1][taker-1], str):
                    # -1 as id starts counting from 1
                    self.connections[giver-1][taker -
                                              1] = Connection(giver, taker)

    def getActiveConnections(self): # returns a list of every active connection in the genome
        activeConnections = []
        for x in self.connections:
            for y in x:
                if isinstance(y, Connection):
                    if y.isActive():
                        activeConnections.append(y)
        return activeConnections
    
    def addInnovation(self, number): # is used by brain to store within the genome what innovations it has
        self.innovations.append(number)

    def setEval(self, score): #allows brain to assign an eval
        self.eval = score
    
    #--getters--#

    def getInnovations(self): 
        return self.innovations

    def getWeightFromConnection(self, x, y):
        return self.connections[x][y].getWeight()

    def getAvgWeight(self):
        return self.avgWeight

    def getEval(self):
        return self.eval

#debugging

