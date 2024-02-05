import pygame


class ScrowInterpreter:

    MAP_LENGTH = 768
    ENEMY_LENGTH = 16

    def __init__(self):
        self._mapVals = []
        self._enemyInfo = []

    def updateValues(self):
        self.f = open('data.scrow', 'rb')
        self.updateMap()
        self.updateEnemy()
        self.f.close()

    def updateMap(self):
        self.f.seek(0)
        self._mapVals = []
        for byte in self.f.read(self.MAP_LENGTH):
            self._mapVals.append(byte)

    def updateEnemy(self):
        self._enemyInfo = []
        self.f.seek(self.MAP_LENGTH + 1)
        for byte in self.f.read(self.ENEMY_LENGTH):
            self._enemyInfo.append(byte)

    def getMap(self):
        return self._mapVals

    def getEnemy(self):
        return self._enemyInfo


scri = ScrowInterpreter

scri.updateValues()
print(scri.getEnemy)
