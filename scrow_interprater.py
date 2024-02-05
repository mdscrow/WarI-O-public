import pygame


class ScrowInterpreter:

    MAP_LENGTH = 768
    ENEMY_LENGTH = 16

    def __init__(self):
        self.mapVals = []

    def updateValues(self):
        self.f = open('data.scrow', 'rb')
        self.updateMap()
        self.updateEnemy()

    def updateMap(self):
        self.f.seek(0)
        self.mapVals = []
        for byte in self.f.read(self.MAP_LENGTH):
            self.mapVals.append(byte)

    def updateEnemy(self):
        self.enemyInfo = []
        self.f.seek(self.MAP_LENGTH + 1)
        for byte in self.f.read(self.ENEMY_LENGTH):
            self.enemyInfo.append(byte)


scri = ScrowInterpreter

scri.updateEnemy()
