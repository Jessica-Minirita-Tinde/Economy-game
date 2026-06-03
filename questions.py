import pygame
import sys
from company import Company
from events import random_event

def draw_text(screen, text, x, y, font_obj, color=(255, 255, 255), center=False):
    img = font_obj.render(text, True, color)
    rect = img.get_rect(topleft=(x, y))
    if center: rect.centerx = x
    screen.blit(img, rect)

def render_event_box(screen, SCREEN_WIDTH, font_bold, font_med, font_small, selected_turns, event_obj, company_obj):
    """Rendu de la zone centrale et retour de la liste des boutons pour la détection de clics."""
    current_button_rects = []
    
    # Position et taille de la box
    ev_w, ev_h = 900, 750
    ev_x, ev_y = (SCREEN_WIDTH - ev_w)//2, 120
    ev_rect = pygame.Rect(ev_x, ev_y, ev_w, ev_h)
    
    # Dessin de la fenêtre
    pygame.draw.rect(screen, (0, 0, 0, 235), ev_rect, border_radius=20)
    pygame.draw.rect(screen, (255, 215, 0), ev_rect, 3, border_radius=20)
    
    # Titre et description de l'événement
    draw_text(screen, event_obj.name.upper(), SCREEN_WIDTH//2, ev_y + 30, font_bold, (255, 215, 0), center=True)
    draw_text(screen, event_obj.description, SCREEN_WIDTH//2, ev_y + 80, font_med, center=True)

    # Gestion des boutons de choix
    mouse_pos = pygame.mouse.get_pos()
    available_choices = [c for c in event_obj.choices if c.available(company_obj, selected_turns)]
    
    for i, choice in enumerate(available_choices):
        by = ev_y + 160 + (i * 180)
        rect = pygame.Rect(ev_x + 50, by, ev_w - 100, 150)
        
        is_hover = rect.collidepoint(mouse_pos)
        color = (60, 60, 75) if is_hover else (45, 45, 45)
        
        pygame.draw.rect(screen, color, rect, border_radius=15)
        pygame.draw.rect(screen, (200, 200, 200) if is_hover else (100, 100, 100), rect, 2, border_radius=15)
        
        # Texte du choix
        draw_text(screen, choice.text, rect.x + 25, rect.y + 15, font_bold)
        
        # Affichage des impacts (Effets)
        eff_list = [f"{k.capitalize()} {'+' if v > 0 else ''}{v}" for k, v in choice.effect.items() if v != 0]
        st_txt = "Impact : " + (", ".join(eff_list) if eff_list else "Neutre")
        draw_text(screen, st_txt, rect.x + 25, rect.y + 65, font_small, (140, 255, 140))
        
        # On ajoute le rectangle et l'objet choix à la liste de retour
        current_button_rects.append((rect, choice))
        
    return current_button_rects