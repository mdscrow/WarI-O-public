import pygame
from constants import *


class Environment:  # one created for every generation, simulates them and evaluates them
    def __init__(self, screen, currentDots):
        self.totalEval = 0
        self.clock = pygame.time.Clock()
        self.screen = screen
        self.currentDots = currentDots

    def drawDots(self):  # draws each dot in its color and position, currently using radius of 3
        for dot in self.currentDots:
            pygame.draw.circle(self.screen, dot.getColor(),
                               dot.getPos(), DOT_RADIUS)

    def drawGoal(self):  # draws the goal
        pygame.draw.circle(self.screen, GOAL_COLOR,
                           GOAL_POSITION, GOAL_RADIUS)

    def checkEvents(self):  # just handles pygame events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

    def runDots(self):  # runs through every dot and makes them move and check if theyre dead
        for step in range(NUM_INSTRUCTIONS):
            print(f'{step} / {NUM_INSTRUCTIONS}')
            numDead = 0
            for dot in self.currentDots:
                if not dot.getIsDead():
                    dot.move(step)
                    dot.checkForDeath(GOAL_POSITION, GOAL_RADIUS, step)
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
        evaluationScore = 0

        if dot.hasWon():
            goalDistance = 0
            evaluationScore += GOAL_BONUS  # victory bonus
            evaluationScore -= dot.getStepAtWin() * TURN_DEDUCTION  # penalty per move
        else:
            goalDistance = dot.getScalarDistance(dot.getPos(), GOAL_POSITION)
        evaluationScore += GOAL_PROXIMITY_MAX - goalDistance

        if not dot.getIsDead():
            evaluationScore += SURVIVAL_BONUS  # survival bonus

        if evaluationScore > 0:  # fixes too low evaluation scores and float scores not working
            return int(evaluationScore)
        else:
            return 1

    def visualUpdates(self):
        self.checkEvents()
        self.screen.fill(BACKGROUND_COLOR)
        self.drawGoal()
        self.drawDots()
        pygame.display.flip()
        self.clock.tick(60)

    def getDots(self):
        return self.currentDots

    def getTotalEval(self):
        return self.totalEval
