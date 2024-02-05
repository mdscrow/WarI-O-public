
class ScrowInterpreter:

    DG1_LENGTH = 768
    DG2_LENGTH = 256
    DG3_LENGTH = 4

    def __init__(self):
        self._dg1Data = []
        self._dg3Pos = []
        self._dg2Info = []

    def updateValues(self):
        self.f = open('data.scrow', 'rb')
        try:
            self.updateDg1()  # DataGroup 1
            self.updateDg2()  # DataGroup 2
            self.updateDg3()  # DataGroup 3
        except:
            self._dg1Data = []
            self._dg2Data = []
            self._dg3Data = []
        self.f.close()

    def updateDg1(self):
        self.f.seek(0)
        self._dg1Data = []
        for byte in self.f.read(self.DG1_LENGTH):
            self._dg1Data.append(byte)

    def updateDg2(self):
        self._dg2Data = []
        self.f.seek(self.DG1_LENGTH)
        for byte in self.f.read(self.DG2_LENGTH):
            self._dg2Data.append(byte)

    def updateDg3(self):
        self._dg3Data = []
        self.f.seek(self.DG1_LENGTH + self.DG2_LENGTH)
        for byte in self.f.read(self.DG3_LENGTH):
            self._dg3Data.append(byte)

    def dGet1(self):
        return self._dg1Data

    def dGet2(self):
        return self._dg2Info

    def dGet3(self):
        return self._dg3Pos
