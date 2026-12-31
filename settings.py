class Settings:
    """A class to hold all the setting parameters"""

    def __init__(self):
        """Initialize the game's settings"""
        
        # Screen settings
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)
        self.ship_speed = 1.5
        self.controller_axis_x = 0
        self.controller_axis_y = 4