from populator import Populator


if __name__ == '__main__':  # runs if this file is run
    running = True
    p = Populator()
    while running:
        p.createNewBatch()
        p.mutateBatch()
        p.runNewEnvironment()
