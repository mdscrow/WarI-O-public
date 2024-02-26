from random import randint
import pygame


class Dot():
    def __init__(self, noInstructions, mutateChance, parent=0):
        self.color = (0, 0, 0)
        self.pos = [0, 0]
        self.acc = [0, 0]
        self.instructions = []
        if parent == 0:
            self.firstGenSetup(noInstructions)
        else:
            self.inheret(parent)
        self.mutate(noInstructions, mutateChance)

    def firstGenSetup(self, nI):
        for instruction in range(nI):
            self.instructions.append([randint(-1, 1), randint(-1, 1)])
        self.color = (randint(0, 255), randint(0, 255), randint(0, 255))

    def inheret(self, p):
        self.instructions = p.instructions

    def performInstruction(self, step):
        self.acc[0] = self.instructions[step][0],
        self.acc[1] = self.instructions[step][1]
        self.move[0] += self.acc[0]
        self.move[1] += self.acc[1]
        self.checkDeath(step)

    def mutate(self, nI, mC):
        for instruction in range(nI):
            roll = randint(0, 1000)
            if roll >= mC*1000:
                self.instructions[instruction] = [
                    randint(-1, 1), randint(-1, 1)]
        for val in self.color:
            val += randint(-8, 8)
            val = val % 255
