import sys
import pygame
from settings import Settings
from ship import Ship

class AlienInvasion:
    """Root class to manage game assets and behavior"""

    def __init__(self):
        """Initialize the game, and create resourses"""
        pygame.init()
        pygame.display.set_caption("Alien Invasion")

        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        self.ship = Ship(self)
        self.running = True
    
    def run_game(self):
        """Start the main loop for the game"""
        while self.running:
            self._check_events()
            self._update_screen()
            self.clock.tick(60)

        # 4. Clean up after the loop finishes
        pygame.quit()
        sys.exit()

    def _check_events(self):
        """Check events in the game"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def _update_screen(self):
        """Update graphics the game"""
        self.screen.fill(self.settings.bg_color)
        self.ship.blitme()
        pygame.display.flip()


if __name__ == '__main__':
    # Make a game instance, and run the game
    ai = AlienInvasion()
    ai.run_game()
