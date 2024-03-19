from subprocess import *
from pyboy import PyBoy
from random import randint
from pyboy.utils import WindowEvent

ROM = '/home/user/WarI-O/Emulation/wario.gbc'
STATE_1 = open('/home/user/WarI-O/Emulation/wario.gbc.state','rb')

inputs = [WindowEvent.PRESS_ARROW_DOWN,WindowEvent.PRESS_ARROW_LEFT,WindowEvent.PRESS_ARROW_RIGHT,WindowEvent.PRESS_ARROW_UP,WindowEvent.PRESS_BUTTON_A,WindowEvent.PRESS_BUTTON_B]
def releaseAll():
    pb.send_input(WindowEvent.RELEASE_ARROW_DOWN)
    pb.send_input(WindowEvent.RELEASE_ARROW_LEFT)
    pb.send_input(WindowEvent.RELEASE_ARROW_RIGHT)
    pb.send_input(WindowEvent.RELEASE_ARROW_UP)
    pb.send_input(WindowEvent.RELEASE_BUTTON_A)
    pb.send_input(WindowEvent.RELEASE_BUTTON_B)


#https://github.com/Baekalfen/PyBoy
#https://baekalfen.github.io/PyBoy/index.html

pb = PyBoy(ROM)
pb.set_emulation_speed(0) # removes limit on speed of emulation
pb.load_state(STATE_1)
wario = pb.game_wrapper

wario.start_game()
pb.tick(5)
while pb.tick():
    releaseAll()
    pb.send_input(inputs[randint(0,len(inputs)-1)])

pb.screen.image.save("Wario1.png") # example of saving a screenshot

pb.send_input(WindowEvent.PRESS_ARROW_DOWN) # this is how to do the inputs


