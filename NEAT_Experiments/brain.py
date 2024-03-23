# controlls innovation numbers and speciation and the like, anything done outside of genomes

from species import *
from genome import *

class Brain():


    def __init__(self):
        self.eden = True
        self.noGenomes = 10
        self.species = []
        self.compatabilityThreshold = 5
        self.excessImportance = 0.8
        self.disjointImportance = 0.8
        self.weightDifferenceImportance = 0.6
        self.genomes = []
        self.oldGenomes = []
        self.innovTracks = []
        self.totalGlobalInnov = 0

    # takes a connection and compares it to all existing innovations, passes the connected node data to addInonvation if not an existing innovation, returns the innovaiton number of the connection
    def newConnectionInnov(self, connection):
        nodeData = connection.getConnectedNodes()
        if self.totalGlobalInnov == 0:  # if the first ever connection
            return self.addInnovation(nodeData)
        else:  # if not the first ever connection
            for innov in self.innovTracks:
                # checks if the nodeData matches an previouslt defined innovations
                if nodeData == innov[0]:
                    # if so it returns that innovation number, ending the function and allowing the connection to update accordingly
                    return innov[1]
                # as the method would have returned by now if there was an existing match we now now to add a new innovation
                return self.addInnovation(nodeData)

    # is passed in a list containing the giver and taker, adds to the innovation tracker a new innovation in the form : [[{giver},{taker}],{self.totalGlobalInnov}]
    def addInnovation(self, nD):
        self.totalGlobalInnov += 1
        self.innovTracks.append([nD, self.totalGlobalInnov])
        self.innovBubbleSort()
        return self.totalGlobalInnov

    def specialize(self):  # loops through every genome and calls compareToSpecies and addSpecies as required (contains a cool algorithm in the else statement)
        initial = True
        for genome in self.genomes:
            if initial == True:
                # genome 1 initial species
                self.addSpecies(genome)
                initial = False
            else:
                specialized = False
                for species in self.species:
                    if specialized == False:
                        specialized = self.compareToSpecies(genome, species)
                if specialized == False:
                    self.addSpecies(genome)
        self.genomes = []
        
    def printInnovations(self):
        for innovation in self.innovTracks:
            print(innovation[0])
        print('----')


    def findTotalEval(self):  # returns the summed evaluation score of the whole population
        totalEval = 0
        for species in self.species:
            species.calcTotalEval()
            totalEval += species.getEval()
        return totalEval

    def reproduce(self):  # calculates each species size, makes each species reproduce one member per population size, selects randomly if there is too few genomes (due to rounding), and removes from the end if there is too many genomes (shouldn't happen)
        if self.eden:
            while len(self.genomes) < self.noGenomes:
                self.genomes.append(Genome())
            self.eden = False
        else:
            self.genomes = []
            totalEval = self.findTotalEval()
            if totalEval == 0: #avoids division by 0 error if all evaluated 0
                totalEval = 1
            for species in self.species:
                species.calcTotalEval()
                size = int((species.getEval()/totalEval)*self.noGenomes)
                for population in range(size):
                    self.genomes.append(species.reproduce())
            while len(self.genomes) < self.noGenomes:
                print(f'missing {self.noGenomes-len(self.genomes)} genomes, adding random population')
                roll = randint(0, len(self.species)-1)
                self.genomes.append(self.species[roll].reproduce())
            while len(self.genomes) > self.noGenomes:
                print(f'population overflowed by {len(self.genomes) - self.noGenomes}, removing excess')
                self.genomes.pop(len(self.genomes)-1)
            self.species = []
        #test
            for genome in self.genomes:
                genome.createPlayer()

    def mutate(self):  # goes through each genome and makes them mutate
        for genome in self.genomes:
            roll = randint(0, 1000)
            genome.mutate(roll)
            genomeConnections = genome.getActiveConnections()
            for connection in genomeConnections:
                genome.addInnovation(self.newConnectionInnov(connection))

    def runGenomes(self): #runs and evaluates the genomes
        for genome in self.genomes:
            rawEvalData = genome.play(200) #evaluates after x frames
            zoneScore = rawEvalData[0] * 255 * 100
            positionScore = rawEvalData[1] * 100
            coinScore = rawEvalData[2] * 1000
            genome.setEval(zoneScore+positionScore+coinScore)


    # selects a random member of the species and compares it to the genome using assesstopology and the formula from the 2002 paper, returns true if compatable and false if not
    def compareToSpecies(self, genome, species):
        randomMember = species.selectRandomMember()
        assessment = self.assessTopology(genome, randomMember)
        compatability = (assessment[1]*self.excessImportance)/self.noGenomes + (assessment[0] *
                                                                                self.disjointImportance)/self.noGenomes + assessment[2]*self.weightDifferenceImportance
        if compatability <= self.compatabilityThreshold:
            species.addMember(genome)
            return True
        else:
            return False

    # between two nodes returns the disjoint, excess and average weight difference
    def assessTopology(self, a, b):
        disjoint = 0
        excess = 0
        topologyA = a.getInnovations()
        topologyB = b.getInnovations()
        rangeA = self.findInnovationRange(topologyA)
        rangeB = self.findInnovationRange(topologyB)
        outstandingA = []
        outstandingB = topologyB.copy()
        commonGenes = []
        # disjoint and excess
        for ainn in topologyA:
            matched = False
            for binn in topologyB:
                if ainn == binn:
                    matched = True
                    try:
                        outstandingB.remove(binn)
                    except ValueError:
                        print(f'list.remove binn not in list')
                    commonGenes.append(ainn)
            if matched == False:
                outstandingA.append(ainn)
        for innov in outstandingA:
            if rangeB[0] >= innov >= rangeB[1]:
                disjoint += 1
            else:
                excess += 1
        # avg weight difference
        totalDiff = 0
        for common in commonGenes:
            geneDetails = self.innovTracks[common-1][0]
            weightA = a.getWeightFromConnection(geneDetails[0]-1, geneDetails[1]-1)
            weightB = b.getWeightFromConnection(geneDetails[0]-1, geneDetails[1]-1)
            totalDiff += abs(weightA-weightB)
        try: #catches rare division by 0 caused by the same weight numbers
            avgDiff = totalDiff/len(commonGenes)
        except ZeroDivisionError:
            avgDiff = 0
        return [disjoint, excess, avgDiff]

    # bubble sorts the innovation numbers, not strictly necissary but just in case
    def innovBubbleSort(self):
        sorting = True
        while sorting:
            sorting = False
            for index in range(len(self.innovTracks)-1):
                if self.innovTracks[index][1] > self.innovTracks[index+1][1]:
                    temp = self.innovTracks[index]
                    self.innovTracks[index] = self.innovTracks[index+1]
                    self.innovTracks[index+1] = temp
                    sorting = True  # continues the loop if any changes are made this cycle
    # returns the highest and lowest innovation values in a topology
    def findInnovationRange(self, topology):
        try:
            lowest = topology[0]
            highest = topology[0]
            for innovation in topology:
                if innovation < lowest:
                    lowest = innovation
                elif innovation > highest:
                    highest = innovation
            return [lowest, highest]
        except IndexError:
            print('innovation ran with no innovations, returning [0,0]')
            return [0,0]

    # creates a new species with the initial member passed in
    def addSpecies(self, initialMember):
        self.species.append(Species(initialMember))


if __name__ == "__main__":
    brain = Brain()
    brain.reproduce()
    while True:
        brain.runGenomes()
        brain.specialize()
        brain.reproduce()
        brain.mutate()
        brain.printInnovations()