'''import pygame
import sys
class ImageBackground:
 def __init__(self):
    pygame.init()
    self.Back=back()
    self.screen=pygame.display.set_mode((self.setting.screen_width,self.settings.screen_height))
    self.screen=pygame.display.set_mode((1200,800))
    pygame.display.set_caption("Image")
    self.Back=back(self)
    self.bg_color=(0,0,0)
 def run_game(self):
    while True:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                sys.exit()
        self.screen.fill(self.bg_color)
        self.screen.fill(self.Back.bg_color)
        self.back.blitme()
        pygame.display.flip()
class back:
    def __init__(self,img_game):
        self.screen=img_game.screen
        self.screen_rect=img_game.screen.get_rect()
        self.image=pygame.image.load("/home/user/Books/Practice/alien_invansion/images/output.bmp")
        self.rect=self.image.get_rect()
        self.rect.midbottom=self.screen_rect.midbottom
    def blitme(self):
        self.screen.blit(self.image,self.rect)
if __name__=='__main__':
    img=ImageBackground()
    img.run_game()'''
import pygame
import sys

class ImageGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((1200, 800))
        pygame.display.set_caption("Image with Character")
        self.bg_color = (0, 0, 0)  
        self.character = Back(self)

    def run_game(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()
            self.screen.fill(self.bg_color)
            self.character.blitme()
            pygame.display.flip()

class Back:
    def __init__(self, img_game):
        self.screen = img_game.screen
        self.screen_rect = img_game.screen.get_rect()
        self.image = pygame.image.load("/home/user/Books/Practice/alien_invansion/images/output.bmp")
        self.rect = self.image.get_rect()
        self.rect.center = self.screen_rect.center

    def blitme(self):
        self.screen.blit(self.image, self.rect)

if __name__ == '__main__':
    game = ImageGame()
    game.run_game()
