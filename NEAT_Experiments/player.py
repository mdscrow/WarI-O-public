from pyboy import *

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
        return self.returnSensorValues()

    def returnSensorValues(self):
        bg = self.pb.tilemap_background[:,:]
        screenValues = []
        for row in bg:
            for tile in row:
                screenValues.append(tile)
        
        
        for spriteID in range(len(self.wario._sprites_on_screen())):
            sprite  = self.pb.get_sprite(spriteID)
            screenValues.append(sprite.y)
            screenValues.append(sprite.x)
        while len(screenValues) < 1100:
            screenValues.append(0)
        return screenValues


p = Player()
x = 0
while True:
    print(p.advanceFrame())