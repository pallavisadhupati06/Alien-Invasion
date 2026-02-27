import sys
import pygame
class BlueWindow:
    def __init__(self):
        pygame.init()
        self.screen=pygame.display.set_mode((500,300))
        pygame.display.set_caption("Blue Window")
        self.bg_color=(135,206,235)
    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    sys.exit()
            self.screen.fill(self.bg_color)
            pygame.display.flip()
if __name__=='__main__':
    bw=BlueWindow()
    bw.run()