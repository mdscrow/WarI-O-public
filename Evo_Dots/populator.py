import pygame
from random import randint
from dot import Dot
from environment import Environment
from constants import *


class Populator:  # creates the new dots and launches the environments,
    def __init__(self) -> None:
        self.generation = 0
        self.PrevDots = []
        self.CurrentDots = []
        self.eden = True  # first generation?
        self.pygameSetup()

    def createNewBatch(self):
        self.CurrentDots = []
        if self.eden:
            for dot in range(NUM_DOTS):
                self.CurrentDots.append(Dot(0, NUM_INSTRUCTIONS))
            self.eden = False
        else:
            for dot in range(NUM_DOTS):
                self.CurrentDots.append(self.reproduceDot())

    def reproduceDot(self):
        roll = randint(0, self.totalEval)
        for parent in self.PrevDots:
            if parent.getEval() >= roll:
                return Dot(parent, NUM_INSTRUCTIONS)
            else:
                roll -= parent.getEval()

    def mutateBatch(self):
        for dot in self.CurrentDots:
            print(f'Mutating {dot}')
            dot.mutate(MUTATION_CHANCE)

    def getNumInstructions(self):
        return NUM_INSTRUCTIONS

    def pygameSetup(self):  # creates the screen
        self.screen = pygame.display.set_mode(
            (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.screen.fill((255, 255, 255))

    def runNewEnvironment(self):
        environment = Environment(
            self, self.CurrentDots, GOAL_POSITION, GOAL_RADIUS, GOAL_PROXIMITY_MAX)
        # input("New environment starting. To continue press enter...")
        environment.runDots()
        print("Environment Finished")
        self.totalEval = environment.getTotalEval()
        self.PrevDots = environment.getDots()
        self.generation += 1
        print(
            f'Current Generation: {self.generation}\n Average Evaluation Score: {self.totalEval/NUM_DOTS}')
