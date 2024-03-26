# bad code, make better later

import pygame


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
        filename = 'File_Stuff (depreciated)/data.scrow'
        if filename.split(".")[-1] != "scrow":
            raise Exception("File is not a .scrow file")
        f = open(filename, "r")
        fl = f.read().split("\n!N!N!N!N\n")
        try:
            temp = fl[0]
            self.offset = int(fl[1] * 100)
        except:
            temp = "0"*1024  # 16*16*4
            self.offset = 0
        f.close
        templist = [temp[i:i+16] for i in range(0, len(temp), 16)]
        importantLines = []
        for i in range(len(templist)):
            if i % 4 <= 1:
                importantLines.append(templist[i])
        finalString = ""
        for line in importantLines:
            for char in range(len(line)):
                if char % 2 == 0:
                    finalString += line[char]
        self.unicodeString = finalString

    def reformat(self):
        returnList = list(self.unicodeString)
        for i in range(len(returnList)):
            returnList[i] = format(ord(returnList[i]), "x")
        self.hexList = returnList

    def createMatrix(self):
        self.matrix = [self.hexList[i:i+16]
                       for i in range(0, len(self.hexList), 16)]

    def getUnicodeString(self):
        return self.unicodeString()

    def getHexList(self):
        return self.hexList

    def getMatrix(self):
        return self.matrix

    def getOffset(self):
        return self.offset


class Displayer():
    def __init__(self) -> None:
        self.tileSize = 100
        self.clock = pygame.time.Clock()
        self.w = 16 * self.tileSize
        self.h = len(reader.getMatrix())*100
        self.tiles = []
        self.scaleX = 1
        self.scaleY = 1

    def pygameStartup(self):
        pygame.init()
        self.screen = pygame.display.set_mode(
            (self.w, self.h), pygame.RESIZABLE)
        displayer.screen.fill("black")
        for y in range(len(reader.getMatrix())):
            for x in range(16):
                self.tiles.append(
                    Tile([x*100, y*100], reader.getMatrix()[y][x], self.tileSize))

    def pygameUpdate(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            elif event.type == pygame.VIDEORESIZE:
                self.screen = pygame.display.set_mode(
                    (event.w, event.h), pygame.RESIZABLE)
                try:
                    self.scaleX = event.w/self.w
                except:
                    self.scaleX = 1
                try:
                    self.scaleY = event.h/self.h
                except:
                    self.scaleY = 1
        for tile in self.tiles:
            tile.updateColors()
            tile.drawSelf()
        pygame.display.flip()
        self.clock.tick(60)

    def setOffset(self, val):
        self.getOffset = val


class Tile():
    def __init__(self, pos, val, size):
        self.error = 1
        self.position = pos
        self.value = val
        self.color = int(val, 16)
        self.size = size
        self.drawSelf()

    def determineOffset(self):
        pass

    def updateColors(self):

        try:
            checkY = self.position[1] // 100
            checkX = self.position[0] // 100
            self.error = 1
            self.color = int(reader.getMatrix()[
                             checkY][checkX], 16) % 255
        except:
            self.error = 0
            self.color = 255

    def drawSelf(self):
        pygame.draw.rect(displayer.screen, (self.color, self.color*self.error, self.color *
                                            self.error), (((self.position[0]+reader.getOffset()) % 1600) * displayer.scaleX, self.position[1] * displayer.scaleY, self.size * displayer.scaleX, self.size * displayer.scaleY))


reader = Reader()
displayer = Displayer()
displayer.pygameStartup()
while True:
    reader.updateMatrix()
    displayer.pygameUpdate()
