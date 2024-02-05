
class ScrowInterpreter:

    MAP_LENGTH = 768
    ENEMY_LENGTH = 16

    def __init__(self):
        self._mapVals = []
        self.warioPos = []
        self._enemyInfo = []
        self._enemyPos = []

    def updateValues(self):
        self.f = open('data.scrow', 'rb')
        try:
            self.updateMap()
            self.updateEnemy()
            self.updateWario()
        except:
            self._mapVals = []
            self.warioPos = []
            self._enemyInfo = []
            self._enemyPos = []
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
        self._enemyPos = []
        self._enemyPos = [self._enemyInfo[5], self._enemyInfo[3]]

    def updateWario(self):
        self.warioPos = []
        self.f.seek(self.MAP_LENGTH + self.ENEMY_LENGTH+1)
        for byte in self.f.read(2):
            self.warioPos.append(byte)

    def getMap(self):
        return self._mapVals

    def getEnemy(self, selector=0):
        if selector == 0:
            return self._enemyInfo
        elif selector == 1:
            return self._enemyPos


scri = ScrowInterpreter()
while True:
    scri.updateValues()
    print(scri.getEnemy())
