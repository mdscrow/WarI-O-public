
class ScrowInterpreter:

    def __init__(self):

        self.outputVals = []
        self.setupFileValues()

    # sets up how many groups of data are present in the file. Based on the header

    def setupFileValues(self):
        # data lengths
        self.DATA_LENGTHS = []  # the list of constants in which the lengths are stored
        f = open('data.scrow', 'rb')
        header = f.readline().strip()  # just gets the first line with whitespace removed
        # converts from bin to string and removes the b''
        header = str(header).strip('b\'')
        for length in header.split(","):
            # splits at every comma and appends that as an integer into the list
            self.DATA_LENGTHS.append(int(length))
        f.close()

    def UpdateData(self):
        self.f = open('data.scrow', 'rb')
        self.outputVals = self.recursiveDataReading()
        self.f.close()

    # dg = datagroup, hp = headPositon, dr = dataRead
    def recursiveDataReading(self, dr=[], dg=0, hp=0):
        print("reccursing")
        pass
        # dataread = dr
        dataRead = dr
        # gets the data using datalengths[dg] and seek(hp)
        self.f.seek(hp)
        for byte in self.f.read(self.DATA_LENGTHS[dg]):
            # appends the data to dataread
            dataRead.append(byte)
        dataGroup = dg + 1
        headPosition = hp + self.DATA_LENGTHS[dg]
        # if not the last in thee list
        if dg < len(self.DATA_LENGTHS)-1:
            # return self.recursiveDataReading(dataread,datagroup,headPosition)
            return self.recursiveDataReading(dataRead, dataGroup, headPosition)
        # else
        # return dataread
        else:
            print('donee')
            return dataRead

    def getData(self, index='*'):
        if index == "*":
            return self.outputVals
        else:
            return self.outputVals[int(index)]


sint = ScrowInterpreter()
sint.UpdateData()
sint.getData()
