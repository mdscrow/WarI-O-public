# Example file showing a basic pygame "game loop"
import pygame
w = 900
h = 600
pygame.init()
window = pygame.display.set_mode((w, h))
clock = pygame.time.Clock()
running = True


class InputStates():
    def __init__(self):
        self.inputs = []

    def readNewInputs(self):
        self.__inputs = open("C:\Users\ohamm\Desktop\NEA\inputs", "r")
        self.inputs = self.__inputs.read().split("\n")
        self.__inputs.close()

    def getState(self, button):
        return int(self.inputs[button])


InputStates = InputStates()

scales = {
    'vert': [57, 104],
    'hori': [104, 57],
    'button': 165//2
}
positions = {
    'up': (213, 145, scales['vert'][0], scales['vert'][1]),
    'down': (213, 306, scales['vert'][0], scales['vert'][1]),
    'left': (109, 249, scales['hori'][0], scales['hori'][1]),
    'right': (270, 249, scales['hori'][0], scales['hori'][1]),
    'a': (700, 166),
    'b': (550, 293)
}


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    window.fill((255, 255, 255))
    InputStates.readNewInputs()

    # drawing buttons
    try:
        pygame.draw.rect(window, (InputStates.getState(4)
                                  * 255, 0, 0), positions['up'], 3)
        pygame.draw.rect(window, (InputStates.getState(5)
                                  * 255, 0, 0), positions['down'], 3)
        pygame.draw.rect(window, (InputStates.getState(3)
                                  * 255, 0, 0), positions['left'], 3)
        pygame.draw.rect(window, (InputStates.getState(2)
                                  * 255, 0, 0), positions['right'], 3)
        pygame.draw.circle(window, (InputStates.getState(0)
                                    * 255, 0, 0), positions['a'], scales['button'], 3)
        pygame.draw.circle(window, (InputStates.getState(1)
                                    * 255, 0, 0), positions['b'], scales['button'], 3)
    except:
        pygame.draw.rect(window, "black", positions['up'], 3)
        pygame.draw.rect(window, "black", positions['down'], 3)
        pygame.draw.rect(window, "black", positions['left'], 3)
        pygame.draw.rect(window, "black", positions['right'], 3)
        pygame.draw.circle(
            window, "black", positions['a'], scales['button'], 3)
        pygame.draw.circle(
            window, "black", positions['b'], scales['button'], 3)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
