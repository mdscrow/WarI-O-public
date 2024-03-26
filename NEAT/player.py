from pyboy import *
from pyboy.utils import WindowEvent
from constants import *

class Player():
    def __init__(self):
        self.pb = PyBoy('Emulation/wario.gbc')
        self.wario = self.pb.game_wrapper
        self.ss1 = open('Emulation/wario.gbc.state','rb')
        self.pb.load_state(self.ss1)
        self.highestScreenValueLen = 0

    def advanceFrame(self,input = None):
        if not input:
            self.pb.tick()
        else:
            self.pb.send_input(WindowEvent.RELEASE_ARROW_DOWN)
            self.pb.send_input(WindowEvent.RELEASE_ARROW_UP)
            self.pb.send_input(WindowEvent.RELEASE_ARROW_LEFT)
            self.pb.send_input(WindowEvent.RELEASE_ARROW_RIGHT)
            self.pb.send_input(WindowEvent.RELEASE_BUTTON_A)
            self.pb.send_input(WindowEvent.RELEASE_BUTTON_B)
            if input[0]:
                self.pb.send_input(WindowEvent.PRESS_ARROW_DOWN)
            if input[1]:
                self.pb.send_input(WindowEvent.PRESS_ARROW_UP)
            if input[2]:
                self.pb.send_input(WindowEvent.PRESS_ARROW_LEFT)
            if input[3]:
                self.pb.send_input(WindowEvent.PRESS_ARROW_RIGHT)
            if input[4]:
                self.pb.send_input(WindowEvent.PRESS_BUTTON_A)
            if input[5]:
                self.pb.send_input(WindowEvent.PRESS_BUTTON_B)
            self.pb.tick()
        return self.returnSensorValues()
    
    def stop(self):
        self.pb.stop()

    def returnSensorValues(self):
        bg = self.pb.tilemap_background[8:24,8:24]
        sensorValues = []
        for row in bg:
            for tile in row:
                sensorValues.append(tile)
        zone = self.pb.memory[0xCA63]
        sensorValues.append(zone)
        for spriteID in range(len(self.wario._sprites_on_screen())):
            sprite  = self.pb.get_sprite(spriteID)
            sensorValues.append(sprite.y)
            sensorValues.append(sprite.x)
        while len(sensorValues) < INPUTS: #filler values for enemy position
            sensorValues.append(0)
        #normalizing
        for value in range(len(sensorValues)):
            sensorValues[value] =  self.normalizeValue(sensorValues[value])
        return sensorValues
    
    def normalizeValue(self,value):
        max = 400
        min = 0
        newValue = (value - min)/(max-min)
        return newValue

    def returnEvalData(self): # returns the data used for evaluation
        zoneMatchup = { #the zones are not nuemerically ordered in memory
            '0':0,
            '1':1,
            '7':2,
            '8':3,
            '9':4,
            '3':5,
            '4':6,
            '5':7

        }
        zoneID = self.pb.memory[0xCA63]
        zone = zoneMatchup[str(zoneID)]
        pos = self.pb.memory[0xCA64]
        coins = self.pb.memory[0xCA05]

        return [zone,pos,coins]
