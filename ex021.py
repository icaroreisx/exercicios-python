import pygame
import time

pygame.init()
pygame.mixer.init()

pygame.mixer.music.load('Guitar_solo.mp3')
pygame.mixer.music.play(-1)

time.sleep(5)

pygame.mixer.music.pause()
print('Pausou')

time.sleep(3)

pygame.mixer.music.unpause()
print('Voltou')