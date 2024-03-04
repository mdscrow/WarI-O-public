from random import randint
from math import sqrt
import pygame


class Constants:  # contains constants
    SCREEN_HEIGHT = 250
    SCREEN_WIDTH = 250
# multiple classes need these constants and this seemed like a better idea rather than
# defining them in every class or passing them through as parameters


class Populator:  # creates the new dots and launches the environments,
    def __init__(self) -> None:
        self.constants = Constants()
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
            (self.constants.SCREEN_WIDTH, self.constants.SCREEN_HEIGHT))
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


class Environment:  # one created for every generation, simulates them and evaluates them
    def __init__(self, populator, currentDots, goalPos, goalRad, maxGoalProximity):
        self.totalEval = 0
        self.clock = pygame.time.Clock()
        self.constants = Constants()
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


class Dot:  # individual dots that are what learn to reach the goal
    def __init__(self, parent, numInstructions):
        self.constants = Constants()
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
        if 0 > self.pos[0] or self.pos[0] > self.constants.SCREEN_WIDTH:
            self.isDead = True
            self.wonGame = False
        if 0 > self.pos[1] or self.pos[1] > self.constants.SCREEN_HEIGHT:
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


if __name__ == '__main__':  # runs if this file is run
    running = True
    p = Populator()
    while running:
        p.createNewBatch()
        p.mutateBatch()
        p.runNewEnvironment()
        print()
