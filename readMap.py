#bad code, make better later

import pygame
import time


class Reader():

    def __init__(self) -> None:
        self.unicodeString = ""
        self.hexList = []
        self.matrix = []
        self.getValuesToRead()
        self.reformat()
        self.createMatrix()

    def updateMatrix(self):
        self.getValuesToRead()
        self.reformat()
        self.createMatrix()

    def getValuesToRead(self):
        f = open("C:\Users\ohamm\Desktop\NEA\mapdata.scrow","r")
        temp = f.read()
        f.close
        templist = [temp[i:i+16] for i in range(0, len(temp), 16)]
        importantLines = []
        for i in range(len(templist)):
            if i%4 <= 1:
                importantLines.append(templist[i])
        finalString = ""
        for line in importantLines:
            for char in range(len(line)):
                if char%2 == 0:
                    finalString += line[char]
        self.unicodeString = finalString

    def reformat(self):
        returnList = list(self.unicodeString)
        for i in range(len(returnList)):
            returnList[i] = format(ord(returnList[i]), "x")
        self.hexList = returnList
    
    def createMatrix(self):
        self.matrix = [self.hexList[i:i+16] for i in range(0, len(self.hexList), 16)]

    def getUnicodeString(self):
        return self.unicodeString()
    
    def getHexList(self):
        return self.hexList
        
    def getMatrix(self):
        return self.matrix

class Displayer():
    def __init__(self) -> None:
        self.tileOffset = 0
        self.tileSize = 100
        self.clock = pygame.time.Clock()
        self.w = 16 * self.tileSize
        self.h = len(reader.getMatrix())*100
        self.tiles = []
    
    def pygameStartup(self):
        pygame.init()
        self.screen = pygame.display.set_mode((self.w, self.h))
        displayer.screen.fill("black")
        for y in range(len(reader.getMatrix())):
            for x in range(16):
                self.tiles.append(Tile([x*100,y*100],reader.getMatrix()[y][x],self.tileSize))

    def pygameUpdate(self):
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
            for tile in self.tiles:
                tile.updateColors()
                tile.drawSelf()
            pygame.display.flip()
            self.clock.tick(60)
    
    def setOffset(self,val):
        self.getOffset = val
            

class Tile():
    def __init__(self,pos,val,size):
        self.error = 1
        self.position = pos
        self.value = val
        self.color = int(val,16)
        self.prevColor = self.color
        self.size = size
        self.drawSelf()

    def updateColors(self):

        try:
            self.error = 1
            self.color = int(reader.getMatrix()[(self.position[1]//100)][(self.position[0]//100 + displayer.tileOffset)%len(reader.getMatrix()[0])],16)%255 
        except:
            self.error = 0
            self.color = 255


    def drawSelf(self):
        pygame.draw.rect(displayer.screen, (self.color,self.color*self.error,self.color*self.error), (self.position[0],self.position[1],self.size,self.size))
        if self.color != self.prevColor:
            displayer.setOffset(self.position[0]//100)
        self.prevColor = self.color
            

        



reader = Reader()
displayer = Displayer()
displayer.pygameStartup()
while True:
    reader.updateMatrix()
    displayer.pygameUpdate()