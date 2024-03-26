import time
import random


class Button():
    def __init__(self, buttonId, lifespan):
        self._buttonId = buttonId
        self.lifespan = lifespan
        self.clearTime = time.time() + self.lifespan

    def getButtonId(self):
        return self._buttonId

    def getLifespan(self):
        return self.lifespan
    
    def getClearTime(self):
        return self.clearTime


class Brain():
    def __init__(self):
        self._presses = []
        self.lastInput = 0
        self.inputTime = time.time() + (random.randint(1, 50)/10)
        self._buttonsDown = ['0', '0', '0', '0', '0', '0']

    def addPress(self, min, max):
        self._presses.append(Button(random.randint(
            0, 5), random.randint(int(min*10), int(max*10))/10))

    def getPresses(self):
        return self._presses()

    def getButtonsDown(self):
        return self._buttonsDown()

    def handleActivePresses(self):
        self._buttonsDown = ['0', '0', '0', '0', '0', '0']
        for press in self._presses:
            if press.getClearTime < time.time():
                self._presses.remove(press)
            else:
                self._buttonsDown[press.getButtonId()] = "1"

    def writeToInputs(self):
        self.__inputs = open("Random Bot/inputs", "w")
        self.__inputs.write("\n".join(self._buttonsDown))
        self.__inputs.close()

    def createNewInputs(self):
        if time.time() > self.inputTime:
            self.addPress(0.1, 5)
            self.inputTime = time.time() + (random.randint(1, 20)/10)

    def start(self):
        while True:
            self.createNewInputs()
            self.handleActivePresses()
            time.sleep(0.05)
            self.writeToInputs()


brain = Brain()
brain.start()
