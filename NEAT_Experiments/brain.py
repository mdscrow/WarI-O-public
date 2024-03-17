# controlls innovation numbers and speciation and the like, anything done outside of genomes

from species import *

class Brain():
    def __init__(self):
        self.noGenomes = 10
        self.species = []
        self.compatabilityThreshold = 0
        self.excessImportance = 0
        self.disjointImportance = 0
        self.weightDifferenceImportance = 0
        self.genomes = []
        self.oldGenomes = []
        self.innovTracks = []
        self.totalGlobalInnov = 0

    def newConnectionInnov(self,connection):
        nodeData = connection.getConnectedNodes()
        if self.totalGlobalInnov == 0: # if the first ever connection
            return self.addInnovation(nodeData)
        else: #if not the first ever connection
            for innov in self.innovTracks:
                if nodeData == innov[0]: #checks if the nodeData matches an previouslt defined innovations
                    return innov[1] # if so it returns that innovation number, ending the function and allowing the connection to update accordingly
                # as the method would have returned by now if there was an existing match we now now to add a new innovation
                return self.addInnovation(nodeData)
            
    def addInnovation(self,nD):
        self.totalGlobalInnov += 1
        self.innovTracks.append([nD, self.totalGlobalInnov])
        self.innovBubbleSort()
        return self.totalGlobalInnov
        
    def specialize(self):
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
                        specialized = self.compareToSpecies(genome,species)
                if specialized == False:
                    self.addSpecies(genome)
    
    def findTotalEval(self):
        totalEval = 0
        for species in self.species:
            totalEval += species.getEval()
        return totalEval

    def reproduce(self):
        self.genomes = []
        totalEval = self.findTotalEval
        for species in self.species:
            species.calcTotalEval()
            size = species.getEval()//totalEval
            for population in range(size):
                self.genomes.append(species.reproduce())
        while len(self.genomes) < self.noGenomes:
            print(f'missing {self.noGenomes-len(self.genomes)} genomes, adding random population')
            roll = randint(0,len(self.species)-1)
            self.genomes.append(self.species[roll].reproduce())
        while len(self.genomes) > self.noGenomes:
            print (f'population overflowed by {len(self.genomes) - self.noGenomes}, removing excess')
            self.genomes.pop(len(self.genomes)-1)

    def mutate(self):
        for genome in self.genomes:
            roll = randint(0,1000)
            genome.mutate(roll)
            genomeConnections = genome.getActiveConnections()
            for connection in genomeConnections:
                genome.addInnovation(self.newConnectionInnov(connection))

        # for each genome
        # roll a number 
        #mutate either extra node extra connection or neither
        # validate whether an extra connection / node is even possible
        # check and update new innovations
        
                
        
            
    def compareToSpecies(self,genome,species):
        randomMember = species.selectRandomMember()
        assessment = self.assessTopology(genome,randomMember)
        compatability = (assessment[1]*self.excessImportance)/self.noGenomes + (assessment[0]*self.disjointImportance)/self.noGenomes + assessment[2]*self.weightDifferenceImportance
        if compatability >= self.compatabilityThreshold:
            species.addMember(genome)
            return True
        else:
            return False


    def assessTopology(self,a,b):
        disjoint = 0
        excess = 0
        topologyA =  a.getInnovations()
        topologyB = b.getInnovations()
        rangeA = self.findInnovationRange(topologyA)
        rangeB = self.findInnovationRange(topologyB)
        outstandingA = []
        outstandingB = topologyB.copy()
        commonGenes = []
        #disjoint and excess
        for ainn in topologyA:
            matched = False
            for binn in topologyB:
                if ainn == binn:
                    matched = True
                    outstandingB.pop(binn)
                    commonGenes.append(ainn)
            if matched == False:
                outstandingA.append(ainn)
        for innov in outstandingA:
            if rangeB[0] >= innov >= rangeB[1]:
                disjoint +=1
            else:
                excess += 1
        #avg weight difference
        totalDiff = 0
        for common in commonGenes:
            geneDetails = self.innovTracks[common][0]
            weightA = a.getWeightFromConnection(geneDetails[0],geneDetails[1])
            weightB = b.getWeightFromConnection(geneDetails[0],geneDetails[1])
            totalDiff += abs(weightA-weightB)
        avgDiff = totalDiff/len(commonGenes)
        return [disjoint, excess,avgDiff]
                        

        
    def innovBubbleSort(self): # keeping this just in case just to be safe for the future but it should really never be needed
        sorting = True
        while sorting:
            sorting = False
            for index in range(self.innovTracks):
                try:
                    if self.innovTracks[index][1] > self.innovTracks[index+1][1]:
                        temp = self.innovTracks[index]
                        self.innovTracks[index] = self.innovTracks[index+1]
                        self.innovTracks[index+1] = temp
                        sorting = True #continues the loop if any changes are made this cycle
                except IndexError: # should catch the error from the last node not having a following node
                    pass

    def findInnovationRange(self,topology):
        lowest = topology[0]
        highest = topology[0]
        for innovation in topology:
            if innovation < lowest:
                lowest = innovation
            elif innovation > highest:
                highest = innovation
        return[lowest,highest]
        




    def addSpecies(self,initialMember):
        self.species.append(Species(initialMember))