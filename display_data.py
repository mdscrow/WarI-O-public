import pygame


class Interpreter:
    def __init__(self, filepath):
        if filepath.split(".")[-1] != 'scrow':
            raise Exception('File not .scrow')
        self.__filepath = filepath
        self.fileSplices: {
            'tiles': 0,
            'offset': 1,
            'enemies': 2
        }

    def readFile(self):
        f = open(self.__filepath)
        self._fileData = f.read().split("\n!N!N!N!N\n")

    def getfileData(self, id="*"):
        if id == "*":
            return self._fileData
        elif type(id) == int:
            return self._fileData[id]
        else:
            return self._fileData[self.fileSplices[id]]
