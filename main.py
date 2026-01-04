import pygame
from classes.TicTacToe import TicTacToe

def main():
    pygame.init()
    
    main_screen : pygame.Surface = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Luffar Schack")
    #background: pygame.Surface = pygame.Surface((main_screen.get_width(), main_screen.get_height()))
    ticTacToe = TicTacToe(
        (main_screen.get_width(), main_screen.get_height())
    )
    # ticTacToe
    
    while True:
        for event in pygame.event.get(): 
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                print(pygame.mouse.get_pos())
                    
        main_screen.blit(ticTacToe, dest=(0, 0))
        pygame.display.flip()
    
    
    
    
    
if __name__ == "__main__":
    main()