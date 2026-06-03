import pygame
import sys
def draw_text(screen, text, x, y, font_obj, color=(255, 255, 255), center=False):
        img = font_obj.render(text, True, color)
        rect = img.get_rect(topleft=(x, y))
        if center: rect.centerx = x
        screen.blit(img, rect)