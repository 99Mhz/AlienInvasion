import sys
import pygame
from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien

class AlienInvasion:
    """Root class to manage game assets and behavior"""

    def __init__(self):
        """Initialize the game, and create resourses"""
        pygame.init()
        pygame.joystick.init()

        if pygame.joystick.get_count() == 0:
            print("No controller detected.")
        else:
            self.pad = pygame.joystick.Joystick(0)
            print(f"Connected: {self.pad.get_name()}")

        pygame.display.set_caption("Alien Invasion")

        self.clock = pygame.time.Clock()
        self.settings = Settings()

        # full screen
        #self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        #self.settings.screen_width = self.screen.get_rect().width
        #self.settings.screen_height = self.screen.get_rect().height
        
        # windowed
        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        self._create_fleet()
        self.running = True
    
    def run_game(self):
        """Start the main loop for the game"""
        while self.running:
            self._check_events()
            self.ship.update()
            self._update_bullets()
            self._update_aliens()
            self._update_screen()
            self.clock.tick(60)

        pygame.quit()
        sys.exit()

    def _check_events(self):
        """Check events in the game"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False  
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type in (pygame.JOYBUTTONDOWN, pygame.JOYAXISMOTION):
                self._check_gamepad_events(event)

    def _check_keydown_events(self, event):
        if event.key == pygame.K_RIGHT:
            # Move the ship right
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            # Move the ship left
            self.ship.moving_left = True
        elif event.key == pygame.K_q:
            self.running = False
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()

    def _check_keyup_events(self, event):
        if event.key == pygame.K_RIGHT:
            # Move the ship right
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            # Move the ship left
            self.ship.moving_left = False

    def _check_gamepad_events(self, event):
        if event.type == pygame.JOYBUTTONDOWN: 
            print(f"Button {event.button} pressed")
            if event.button in self.settings.controller_fire_buttons:
                self._fire_bullet()
        elif event.type == pygame.JOYAXISMOTION:
            if event.axis == self.settings.controller_axis_x:
                # Left/right: 1 is right, -1 is left, near 0 is released
                self.ship.moving_right = event.value > 0.5
                self.ship.moving_left = event.value < -0.5

    def _fire_bullet(self):
        """ Create a  new bullet and add it to the bullet group """
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)

    def _update_bullets(self):
        """ Update position of bullets and get rid of old bullets """
        self.bullets.update()

        # get rid of old bullets 
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)

    def _create_ailen(self, x_position, y_position):
        """ Create an alien and place it in the row """
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = x_position 
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    def _create_fleet(self):
        """ Create the fleet of aliens """
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size

        # create aliens the width of the screen with a with of one alien between them 
        current_x, current_y = alien_width, alien_height
        while current_y < (self.settings.screen_height - 3 * alien_height):
            while current_x < (self.settings.screen_width - 2 * alien_width):
                self._create_ailen(current_x, current_y)
                current_x += 2 * alien_width

            # Finish a row; reset x val, and inc y
            current_x = alien_width
            current_y += 2* alien_height

    def _change_fleet_direction(self):
        """ Drop the entire fleet and change the fleet's direction """
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def _check_fleet_edges(self):
        """ Respond appropriately if any alies have reached an edge"""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _update_aliens(self):
        """ Update the position of all the aliens in the fleet """
        self._check_fleet_edges()
        self.aliens.update()

    def _update_screen(self):
        """Update graphics the game"""
        self.screen.fill(self.settings.bg_color)

        # bullets
        for bullet in self.bullets.sprites():
            bullet.draw() 
        self.ship.blitme()

        # aliens
        self.aliens.draw(self.screen)

        pygame.display.flip()


if __name__ == '__main__':
    # Make a game instance, and run the game
    ai = AlienInvasion()
    ai.run_game()
