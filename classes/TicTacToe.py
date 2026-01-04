import pygame

from classes.Piece import Piece

class TicTacToe(pygame.Surface):
    def __init__(self, size: tuple):
        super().__init__(size)
        self.grid_image = pygame.image.load("Images\\Tic-Tac-Toe-Grid.jpg").convert_alpha()
        self.grid_image = pygame.transform.scale(self.grid_image, size)
        self.grid : list[Piece] = [
            None, None, None,
            None, None, None,
            None, None, None
        ]
        
        self.blit(self.grid_image, (0, 0))
        
    def add_piece(self, index: int, piece: Piece):
        if piece.is_x:
            self.blit(piece.x_image, pygame.mouse.get_pos())
        if piece.is_o:
            self.blit(piece.o_image, pygame.mouse.get_pos())
        self.grid.insert(index, piece)
    
    def is_winner(self) -> bool:
        return self.check_rows() or self.check_columns() or self.check_diagonal()
    
    def check_rows(self) -> bool:
        for index in range(0, len(self.grid), 3):
            if self.grid[index] is not None and self.grid[index] == self.grid[index+1] == self.grid[index+2]:
                return True
        return False

    def check_columns(self) -> bool:
        for index in range(0, len(self.grid), 1):
            if self.grid[index] is not None and self.grid[index] == self.grid[index+3] == self.grid[index+6]:
                return True
        return False
    
    def check_diagonal(self) -> bool:
        if self.grid[0] == self.grid[4] == self.grid[8] and self.grid[0] is not None:
            return True
        if self.grid[2] == self.grid[4] == self.grid[6] and self.grid[0] is not None:
            return True
        return False
                
        