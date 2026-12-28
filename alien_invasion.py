import sys
import pygame

class AlienInvasion:
    """Root class to manage game assets and behavior"""

    def __init__(self):
        """Initialize the game, and create resourses"""
        pygame.init()

        self.screen = pygame.display.set_mode((1200,800))
        pygame.display.set_caption("Alien Invasion")
        
        self.running = True
    
    def run_game(self):
        """Start the main loop for the game"""
        while self.running:
            self._check_events()
            self._update_screen()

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
        self.screen.fill((230, 230, 230))
        pygame.display.flip()


if __name__ == '__main__':
    # Make a game instance, and run the game
    ai = AlienInvasion()
    ai.run_game()
