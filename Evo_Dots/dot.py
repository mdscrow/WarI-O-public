import pygame
from constants import *
from random import randint
from math import sqrt


class Dot:  # individual dots that are what learn to reach the goal
    def __init__(self, parent, numInstructions):
        self.eval = 0
        self.wonStep = 0
        self.instructions = []
        self.pos = [125, 200]  # temp values
        self.acc = [0, 0]
        self.numInstructions = numInstructions
        self.parent = parent
        self.color = (0, 0, 0)
        self.isDead = False
        self.wonGame = False
        self.moveSpeed = 1
        self.inheret()

    def inheret(self):  # creates the base instructions for the dot
        if self.parent == 0:  # if no parent
            for instruction in range(self.numInstructions):
                self.instructions.append([randint(-1, 1), randint(-1, 1)])
            self.color = (randint(0, 255), randint(0, 255), randint(0, 255))

        else:  # if parent
            self.instructions = self.parent.getInstructions()
            self.color = self.parent.getColor()

    def mutate(self, mutChance):  # tweaks the instructions slightly based on mutChance
        # instructions
        newInstructions = []
        for instruction in self.instructions:
            roll = randint(0, 1000)
            if roll <= mutChance*1000:
                instruction = [randint(-1, 1), randint(-1, 1)]
            newInstructions.append(instruction)
        self.instructions = newInstructions.copy()
        # color
        # self.color = (randint(0, 255), randint(0, 255), randint(0, 255))

    def move(self, step):  # updates acc based on the instructions and then position based on acc
        self.acc[0] += self.instructions[step][0]
        self.acc[1] += self.instructions[step][1]
        self.pos[0] += self.acc[0] * self.moveSpeed
        self.pos[1] += self.acc[1] * self.moveSpeed

    # checks for conditions meaning that this cell is dead
    def checkForDeath(self, goalPos, goalRad, step):
        # boundary
        if 0 > self.pos[0] or self.pos[0] > SCREEN_WIDTH:
            self.isDead = True
            self.wonGame = False
        if 0 > self.pos[1] or self.pos[1] > SCREEN_HEIGHT:
            self.isDead = True
            self.wonGame = False
        # goal
        if self.getScalarDistance(self.pos, goalPos) <= goalRad:
            self.isDead = True
            self.wonGame = True
            self.wonStep = step

    # returns the scalar distance between 2 sets of coordinates
    def getScalarDistance(self, a, b):
        distX = a[0]-b[0]
        distY = a[1]-b[1]
        scalarDistance = sqrt(distX**2 + distY**2)
        return scalarDistance

# ----------------Getters and Setters from here----------------#
    def getPos(self):
        return self.pos

    def getColor(self):
        return self.color

    def getInstructions(self):
        return self.instructions

    def hasWon(self):
        return self.wonGame

    def getTurnsBeforeWon(self):
        return self.wonStep

    def getIsDead(self):
        return self.isDead

    def getEval(self):
        return self.eval

    def setEval(self, val):
        self.eval = val
