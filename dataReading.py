from subprocess import Popen
from os import kill
import signal
from ctypes import *
from sys import platform
import psutil

if __name__ == "__main__":  # testing
    p = Popen(['open', '-n', '/Applications/mGBA.app',
              '--args', '-d', '-t', '/Users/owen/NEA/WarI-O/wario.ss1', '/Users/owen/NEA/WarI-O/wario.gbc'])
    # open -n /Applications/mGBA.app --args -d -t /Users/owen/NEA/WarI-O/wario.ss1 /Users/owen/NEA/WarI-O/wario.gbc
    pid = p.pid

    address = 0x0000  # where to read from while in the memory

    print(f"Process ID: {pid}")
    input("press enter to end")
    # https://pypi.org/project/PyMemoryEditor/
    # ?

    if platform == "win32":
        # https://stackoverflow.com/questions/52521963/reading-data-from-process-memory-with-python
        pass
    if platform == "linux":
        pass
    if platform == "darwin":  # mac
        pass

p.terminate()  # TODO: fix, not working on mac.
