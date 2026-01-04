import pygame

class Piece():
    def __init__(self, size: tuple):
        super().__init__(size)
        self.x_image = pygame.image.load("Images\\X.png").convert_alpha()
        self.x_image = pygame.transform.scale(self.x_image, size)
        self.o_image = pygame.image.load("Images\\O.png").convert_alpha()
        self.o_image = pygame.transform.scale(self.o_image, size)
        
        # self.is_x = False
        # self.is_o = False
        
    # def add_piece(self):
    #     pass