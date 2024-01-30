import pygame


class Interpreter:
    def __init__(self, filepath):
        if filepath.split(".")[-1] != 'scrow':
            raise Exception('File not .scrow')
        self.filepath = filepath

    def readFile(self):
        f = open(self.filepath)
        fileData = f.read().split("\n!N!N!N!N\n")
