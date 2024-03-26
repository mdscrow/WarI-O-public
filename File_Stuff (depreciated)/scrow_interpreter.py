
class ScrowInterpreter:

    def __init__(self, filepath=''):

        self.path = self.checkFileValid(filepath)
        self.outputVals = []
        self.setup()

    # sets up how many groups of data are present in the file. Based on the header

    def checkFileValid(self, path):

        if path == '':
            raise Exception('File not specified')
        elif path.split(".")[-1] == 'scrow':
            return path
        else:
            raise Exception('file not valid')

    def setup(self):
        # data lengths
        self.DATA_LENGTHS = []  # the list of constants in which the lengths are stored
        f = open(self.path, 'rb')
        header = f.readline().strip()  # just gets the first line with whitespace removed
        # converts from bin to string and removes the b''
        header = str(header).strip('b\'')
        for length in header.split(","):
            # splits at every comma and appends that as an integer into the list
            self.DATA_LENGTHS.append(int(length))
        f.close()

    def UpdateData(self):
        self.f = open(self.path, 'rb')
        self.outputVals = self.recursiveDataReading()
        self.f.close()

    # dg = datagroup, hp = headPositon, dr = dataRead
    def recursiveDataReading(self, dr=[], dg=0, hp=0):
        pass
        # dataread = dr
        dataRead = dr
        currentlyReading = []
        # gets the data using datalengths[dg] and seek(hp)
        self.f.seek(hp)
        for byte in self.f.read(self.DATA_LENGTHS[dg]):
            currentlyReading.append(byte)
        dataGroup = dg + 1
        headPosition = hp + self.DATA_LENGTHS[dg]
        dataRead.append(currentlyReading)
        # if not the last in the list
        if dg < len(self.DATA_LENGTHS)-1:
            return self.recursiveDataReading(dataRead, dataGroup, headPosition)
        else:
            return dataRead

    def getData(self, index='*'):
        if index == "*":
            return self.outputVals
        else:
            return self.outputVals[int(index)]


scri = ScrowInterpreter('File_Stuff (depreciated)/data.scrow')
scri.setup()
scri.UpdateData()
print(scri.getData())
