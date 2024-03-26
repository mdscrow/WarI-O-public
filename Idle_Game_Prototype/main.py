import pygame
import pygame.freetype
from random import randint
from math import sqrt


class Clicker():

    
    CLOCK = pygame.time.Clock()
    BASE_WIDTH = 1024
    BASE_HEIGHT = 512
    PULSE_LENGTH = 10
    PULSE_SCALE = 0.05
    POINTS_OFFSET_X = 48
    POINTS_OFFSET_Y = 32
    FONT_BASE = 50


    def __init__(self) -> None:
        #inits
        pygame.init()
        pygame.freetype.init()
        #scale and screen
        self.globalScale = [1,1]
        self.meanGlobalScale = 1
        self.screenWidth = self.BASE_WIDTH
        self.screenHeight = self.BASE_HEIGHT
        self.MAIN_WINDOW = pygame.display.set_mode((self.screenWidth,self.screenHeight),pygame.RESIZABLE)
        self.scoreFont = pygame.freetype.Font('Chewy-Regular.ttf',self.FONT_BASE, )
        self.bgc = (0,0,0)
        #
        self.totalPoints = 0
        self.points = 0
        self.prevPoints = 0
        self.clickerPulse = 0
        self.clickerRad = 100
        self.baseCR = self.clickerRad
        self.onClicker = False
        self.game = True
        
    
    def run(self):
        while self.game == True:
            self.CLOCK.tick(60)
            self.drawClicker()
            self.eventHandler()
            self.checkPoints()
            self.updatePoints()
            pygame.display.flip()

    def eventHandler(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

            if event.type == pygame.MOUSEMOTION:
                self.clickerColl() #only checks for collision when mouse moved
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    self.checkClick()

            if event.type == pygame.VIDEORESIZE:
                self.screenWidth = event.w
                self.screenHeight = event.h
                self.globalScale = [self.screenWidth/self.BASE_WIDTH,self.screenHeight/self.BASE_HEIGHT]
                self.meanGlobalScale = (self.globalScale[0]+self.globalScale[1])/2
                self.scoreFont.size = self.FONT_BASE * self.meanGlobalScale

            if event.type == pygame.KEYDOWN: #keyboard inputs
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    
    def clickerColl(self): #
        self.cursorPos = pygame.mouse.get_pos()
        xDif = self.cursorPos[0] - self.screenWidth//2
        yDif = self.cursorPos[1] - self.screenHeight//2
        if sqrt(xDif**2 + yDif**2) <= self.baseCR:
            self.onClicker = True
        else:
            self.onClicker = False

    def checkPoints(self):
        if self.prevPoints != self.points:
            self.updateBG()
            self.prevPoints = self.points

    def updateBG(self):
        BGcolors = {"black":(0,0,0),
                    "red":(220,20,60),
                    "pink":(255,105,180),
                    "blue":(32,178,170),
                    "gold":(255,215,0)}
        if self.points >= 100000:
            self.bgc = BGcolors["gold"]
        elif self.points >= 10000:
            self.bgc = BGcolors["pink"]
        elif self.points >= 1000:
            self.bgc = BGcolors["blue"]
        elif self.points >= 100:
            self.bgc = BGcolors["red"]
        else:
            self.bgc = BGcolors["black"]
    
    def waveMaker(self):
        pass
    
    def updatePoints(self):
        print(self.points,self.scoreFont.size)
        pointSurface, pygame.surface =  self.scoreFont.render(f'$: {str(self.points)}', (255,255,255),self.bgc)
        self.MAIN_WINDOW.blit(pointSurface, (self.POINTS_OFFSET_X * self.globalScale[0], self.POINTS_OFFSET_Y * self.globalScale[1]))


    def checkClick(self):
        if self.onClicker == True:
            self.clickerClicked()

    def clickerClicked(self):
        self.clickerPulse = self.PULSE_LENGTH
        self.points += 1
        self.totalPoints += 1

    def clickerSizeModifier(self):
        returnSize = self.baseCR #initial
        #hover modifier
        if self.onClicker:
            returnSize = returnSize * 1.05
        #window scale modifier
        returnSize = returnSize * self.meanGlobalScale
        #clicked anim
        if self.clickerPulse > 0:
            pulseScale = 1 + (self.PULSE_SCALE*self.clickerPulse/(self.PULSE_LENGTH//2))
            returnSize = returnSize * pulseScale
            self.clickerPulse = self.clickerPulse - 1 #lower the pulse by one
            
        return returnSize
    
    def drawClicker(self):
        self.MAIN_WINDOW.fill(self.bgc)
        pygame.draw.circle(self.MAIN_WINDOW, center=(self.screenWidth//2,self.screenHeight//2),radius=self.clickerSizeModifier(),color=(255,255,255))
        

clicker = Clicker()
clicker.run()
