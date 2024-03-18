from subprocess import *

p = Popen(["mgba", "-d3", "-t", "/home/user/WarI-O/Emulation/wario.ss1", "/home/user/WarI-O/Emulation/wario.gbc"],stdin=PIPE ,text=True)
while True:
    print('n')
    p.communicate("n")[0]