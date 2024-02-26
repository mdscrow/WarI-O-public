from random import randint
import pygame


class Populator:
    def __init__(self) -> None:
        self.PrevDots = []
        self.CurrentDots = []
        self.numDots = 0
        self.mutChance = 0
        self.totalPerf = 0
        self.individualPerfs = []
        self.eden = True  # first generation?

    def createNewBatch(self, eden):
        if eden:
            for dot in range(self.numDots):
                self.CurrentDots.append(Dot(0))
        else:
            pass  # inhert / mutation code

    def mutateBatch(self):
        for dot in self.CurrentDots:
            dot.mutate(self.mutChance)


class Environment:
    def __init__(self):
        self.currentDots = []
        self.goalPos = []
        self.goalRad = 0

    def pygameSetup(self):
        self.screen = pygame.display.set_mode((250, 250))
        self.screen.fill((255, 255, 255))

    def drawDots(self):
        for dot in self.currentDots:
            pygame.draw.circle(self.screen, dot.getColor(), dot.getPos())

    def pygameUpdates(self):
        self.drawDots()
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()


class Dot:
    def __init__(self, parent):
        self.instructions = []
        self.parent = parent
        self.color = ()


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
