import pygame
from pygame.sprite import Sprite

class Alien(Sprite):
    """ A class to reprwsent a single alien in the fleet """

    def __init__(self, ai_game):
        """ Initialize the alien and set its starting position """
        super().__init__()
        self.screen = ai_game.screen

        # Load the alien image and set its rest attribute
        self.image = pygame.image.load('images/alien.png').convert_alpha()
        self.rect = self.image.get_rect()

        # Start each new alien near the top left of the screeb
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        # Store the alien's exact horizonal position
        self.x = float(self.rect.x)
