##############################
#This is the start of main.py#
##############################

import os
import sys
import pygame

from core.assets import get_images
from core.utils import T, load_textmap
from core.state import GameState

def main():
    pygame.init()
    pygame.font.init()
    state = GameState()
    state.run()

if __name__ == "__main__":
    main()
    
###########
####EoF####
###########