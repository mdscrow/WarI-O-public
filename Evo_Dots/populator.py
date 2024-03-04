import pygame
from random import randint
from dot import Dot
from environment import Environment
from constants import *


class Populator:  # creates the new dots and launches the environments,
    def __init__(self) -> None:
        self.generation = 0
        self.maxGoalScore = 175  # temp values
        self.goalPos = [75, 125]
        self.goalRad = 10
        self.PrevDots = []
        self.CurrentDots = []
        self.numDots = 100
        self.numInstructions = 100
        self.mutChance = 0.1
        self.eden = True  # first generation?
        self.pygameSetup()

    def createNewBatch(self):
        self.CurrentDots = []
        if self.eden:
            for dot in range(self.numDots):
                self.CurrentDots.append(Dot(0, self.numInstructions))
            self.eden = False
        else:
            for dot in range(self.numDots):
                self.CurrentDots.append(self.reproduceDot())

    def reproduceDot(self):
        roll = randint(0, self.totalEval)
        for parent in self.PrevDots:
            if parent.getEval() >= roll:
                return Dot(parent, self.numInstructions)
            else:
                roll -= parent.getEval()

    def mutateBatch(self):
        for dot in self.CurrentDots:
            print(f'Mutating {dot}')
            dot.mutate(self.mutChance)

    def getNumInstructions(self):
        return self.numInstructions

    def pygameSetup(self):  # creates the screen
        self.screen = pygame.display.set_mode(
            (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.screen.fill((255, 255, 255))

    def runNewEnvironment(self):
        environment = Environment(
            self, self.CurrentDots, self.goalPos, self.goalRad, self.maxGoalScore)
        # input("New environment starting. To continue press enter...")
        environment.runDots()
        print("Environment Finished")
        self.totalEval = environment.getTotalEval()
        self.PrevDots = environment.getDots()
        self.generation += 1
        print(
            f'Current Generation: {self.generation}\n Average Evaluation Score: {self.totalEval/self.numDots}')
