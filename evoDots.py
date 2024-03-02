from random import randint
from math import sqrt
import pygame


class Populator:
    def __init__(self) -> None:
        self.PrevDots = []
        self.CurrentDots = []
        self.numDots = 0
        self.numInstructions = 0
        self.mutChance = 0
        self.totalPerf = 0
        self.individualPerfs = []
        self.eden = True  # first generation?

    def createNewBatch(self, eden):
        self.PrevDots = self.CurrentDots
        self.CurrentDots = []
        if eden:
            for dot in range(self.numDots):
                self.CurrentDots.append(Dot(0, self.numInstructions))
                self.eden = False
        else:
            for dot in range(self.numDots):
                self.CurrentDots.append()  # still need more data for this unfinished for now

    def mutateBatch(self):
        for dot in self.CurrentDots:
            dot.mutate(self.mutChance)

    def getNumInstructions(self):
        return self.numInstructions


class Environment:
    def __init__(self, populator, maxGoalProximity):
        self.maxGoalProximity = maxGoalProximity
        self.populator = populator
        self.currentDots = []
        self.goalPos = []
        self.goalRad = 0

    def pygameSetup(self):
        self.screen = pygame.display.set_mode((250, 250))
        self.screen.fill((255, 255, 255))

    def drawDots(self):
        for dot in self.currentDots:
            pygame.draw.circle(self.screen, dot.getColor(),
                               dot.getPos(), 3)

    def drawGoal(self):
        pygame.draw.circle(self.screen, (0, 0, 0), self.goalPos)

    def pygameUpdates(self):
        self.drawDots()
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

    def runDots(self):
        for step in range(self.populator.getNumInstructions()):
            numDead = 0
            for dot in self.currentDots:
                if not dot.getIsDead():
                    numDead += 1
                    dot.move(step)
                if numDead >= len(self.currentDots()):
                    self.end()
            self.drawDots()

    def end(self):
        for dot in self.currentDots():
            dot.setEval(self.evaluate(dot))

    def evaluate(self, dot):
        # goal proximity
        evaluationScore = 0
        if dot.hasWon():
            goalDistance = 0
        else:
            xFromGoal = self.goalPos[0] - dot.getPos()[0]
            yFromGoal = self.goalPos[1] - dot.getPos()[1]
            goalDistance = sqrt(xFromGoal**2 + yFromGoal**2)
        evaluationScore += self.maxGoalProximity - goalDistance
        # turns before win
        if dot.hasWon():
            evaluationScore -= dot.getTurnsBeforeWon()
        return evaluationScore


class Dot:
    def __init__(self, parent, numInstructions=0):
        self.eval = 0
        self.wonStep = 0
        self.instructions = []
        self.pos = []
        self.acc = []
        self.numInstructions = numInstructions
        self.parent = parent
        self.color = (0, 0, 0)
        self.isDead = False
        self.wonGame = False

    def inheret(self):

        if self.parent == 0:  # if no parent
            for instruction in range(self.numInstructions):
                self.instructions.append([randint(-1, 1), randint(-1, 1)])
            self.color = (randint(0, 255), randint(0, 255), randint(0, 255))

        else:  # if parent
            self.instructions = self.parent.getInstructions()
            self.color = self.parent.getColor()

    def mutate(self, mutChance):
        # instructions
        for instruction in self.instructions():
            roll = randint(0, 1000)
            if roll <= mutChance:
                instruction[0] = randint(-1, 1)
                instruction[1] = randint(-1, 1)
        # color
        self.color[0] += randint(8)
        self.color[1] += randint(8)
        self.color[2] += randint(8)

    def move(self, step):
        self.acc[0] += self.instructions[step][0]
        self.acc[1] += self.instructions[step][1]
        self.pos[0] += self.acc[0]
        self.pos[1] += self.acc[1]

    def checkForDeath(self):
        pass

    def getPos(self):
        return self.pos

    def getColor(self):
        return self.color

    def getIntructions(self):
        return self.instructions

    def hasWon(self):
        return self.wonGame

    def getTurnsBeforeWon(self):
        return self.wonStep

    def getIsDead(self):
        return self.isDead

    def setEval(self, val):
        self.eval = val


e = Environment()
e.pygameSetup()
pygame.display.flip()
while True:
    e.pygameUpdates()

# class Dot():
#     def __init__(self, noInstructions, mutateChance, parent=0):
#         self.color = (0, 0, 0)
#         self.pos = [0, 0]
#         self.acc = [0, 0]
#         self.instructions = []
#         if parent == 0:
#             self.firstGenSetup(self.noInstructions)
#         else:
#             self.inheret(parent)
#         self.mutate(self.noInstructions, self.mutateCha)

#     def firstGenSetup(self, nI):
#         for instruction in range(nI):
#             self.instructions.append([randint(-1, 1), randint(-1, 1)])
#         self.color = (randint(0, 255), randint(0, 255), randint(0, 255))

#     def inheret(self, p):
#         self.instructions = p.getInstructions()
#         self.color = p.getColor()

#     def performInstruction(self, step):
#         self.acc[0] = self.instructions[step][0],
#         self.acc[1] = self.instructions[step][1]
#         self.move[0] += self.acc[0]
#         self.move[1] += self.acc[1]
#         self.checkDeath(step)

#     def mutate(self, nI, mC):
#         for instruction in range(nI):
#             roll = randint(0, 1000)
#             if roll >= mC*1000:
#                 self.instructions[instruction] = [
#                     randint(-1, 1), randint(-1, 1)]
#         for val in self.color:
#             val += randint(-8, 8)
#             val = val % 255

#     def getPos(self):
#         return self.pos

#     def getInstructions(self):
#         return self.instructions

#     def getColor(self):
#         return self.color
