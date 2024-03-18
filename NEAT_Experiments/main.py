from subprocess import *
from pyboy import PyBoy

ROM = open('/home/user/WarI-O/Emulation/wario.gbc','rb')
STATE_1 = open('/home/user/WarI-O/Emulation/wario.gbc.state')


#https://github.com/Baekalfen/PyBoy
#https://baekalfen.github.io/PyBoy/index.html

pb = PyBoy(ROM)
pb.load_state(STATE_1)