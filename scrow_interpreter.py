
class ScrowInterpreter:

    def __init__(self):
        self.outputVals = []
        self.setupFileValues()

    # sets up how many groups of data are present in the file. Based on the header

    def setupFileValues(self):
        # data lengths
        self.DATA_LENGTHS = []  # the list of constants in which the lengths are stored
        f = open('data.scrow')
        header = f.readline().strip()  # just gets the first line with whitespace removed
        for length in len(header.split(",")):
            # splits at every comma and appends that as an integer into the list
            self.DATA_LENGTHS.append(int(length))
        f.close()

    # dg = datagroup, hp = headPositon, dr = dataRead
    def recursiveDataReading(self, dr=[], dg=0, hp=0):
        pass
        # gets the data using datalengths[dg] and seek(hp)
        # dataread = dr
        # appends the data to dataread
        # datagroup = dg + 1
        # headPosition = hp + datalengths[dg]
        # if not the last in thee list
        # return self.recursiveDataReading(datagroup,headPosition)
        # else
        # return dataread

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


sint = ScrowInterpreter()
