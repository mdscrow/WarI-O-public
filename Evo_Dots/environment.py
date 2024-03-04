import pygame
from constants import *


class Environment:  # one created for every generation, simulates them and evaluates them
    def __init__(self, populator, currentDots, goalPos, goalRad, maxGoalProximity):
        self.totalEval = 0
        self.clock = pygame.time.Clock()
        self.maxGoalProximity = maxGoalProximity
        self.populator = populator
        self.currentDots = currentDots
        self.goalPos = goalPos
        self.goalRad = goalRad

    def drawDots(self):  # draws each dot in its color and position, currently using radius of 3
        for dot in self.currentDots:
            pygame.draw.circle(self.populator.screen, dot.getColor(),
                               dot.getPos(), 3)

    def drawGoal(self):  # draws the goal
        pygame.draw.circle(self.populator.screen, (0, 0, 0),
                           self.goalPos, self.goalRad)

    def checkEvents(self):  # just handles pygame events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

    def runDots(self):  # runs through every dot and makes them move and check if theyre dead
        for step in range(self.populator.getNumInstructions()):
            print(f'{step} / {self.populator.getNumInstructions()}')
            numDead = 0
            for dot in self.currentDots:
                if not dot.getIsDead():
                    dot.move(step)
                    dot.checkForDeath(self.goalPos, self.goalRad, step)
                else:
                    numDead += 1
                if numDead >= len(self.currentDots):
                    self.end()
                    return
            self.visualUpdates()
        self.end()

    def end(self):
        for dot in self.currentDots:
            evalue = self.evaluate(dot)
            dot.setEval(evalue)
            self.totalEval += evalue

    def evaluate(self, dot):  # calculates an eval score for the dot passed in
        # goal proximity
        evaluationScore = 0
        if dot.hasWon():
            goalDistance = 0
            evaluationScore += 10000  # victory bonus
        else:
            goalDistance = dot.getScalarDistance(dot.getPos(), self.goalPos)
        evaluationScore += self.maxGoalProximity - goalDistance
        if not dot.getIsDead():
            evaluationScore += 200  # survival bonus
        if evaluationScore > 0:
            return int(evaluationScore)
        else:
            return 0

    def visualUpdates(self):
        self.checkEvents()
        self.populator.screen.fill((255, 255, 255))
        self.drawGoal()
        self.drawDots()
        pygame.display.flip()
        self.clock.tick(60)

    def getDots(self):
        return self.currentDots

    def getTotalEval(self):
        return self.totalEval
