import pygame
import sys
from utils import draw_text

def render_menu(screen, background_path="assets/background.jpg"):
    """
    Affiche le menu et attend que l'utilisateur valide.
    Retourne (user_name, selected_turns)
    """
    # --- CONFIGURATION LOCALE ---
    clock = pygame.time.Clock()
    SCREEN_WIDTH, SCREEN_HEIGHT = screen.get_size()

    # Polices
    title_font = pygame.font.SysFont("Arial", 50, bold=True)
    font_med = pygame.font.SysFont("Arial", 28)
    font_bold = pygame.font.SysFont("Arial", 30, bold=True)
    font_small = pygame.font.SysFont("Arial", 24)

    # Assets
    try:
        img_bg = pygame.transform.scale(pygame.image.load(background_path), (SCREEN_WIDTH, SCREEN_HEIGHT))
    except:
        img_bg = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        img_bg.fill((30, 30, 30))

    # Variables de saisie
    user_name = ""
    selected_turns = 10

    # --- BOUCLE DU MENU ---
    menu_running = True
    while menu_running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    user_name = user_name[:-1]
                elif event.key == pygame.K_RETURN and user_name.strip() != "":
                    # ON SORT DE LA BOUCLE ET ON RETOURNE LES VALEURS
                    return user_name, selected_turns
                else:
                    if len(user_name) < 15 and event.unicode.isprintable():
                        user_name += event.unicode
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                center_x = SCREEN_WIDTH // 2
                for i, val in enumerate([10, 15, 20]):
                    bx = (center_x - 225) + (i * 175)
                    if pygame.Rect(bx, 610, 120, 60).collidepoint(event.pos):
                        selected_turns = val

        # --- DESSIN (RENDER) ---
        screen.blit(img_bg, (0, 0))
        
        # Overlay
        overlay_w, overlay_h = 800, 650
        overlay = pygame.Surface((overlay_w, overlay_h), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 220))
        screen.blit(overlay, ((SCREEN_WIDTH - overlay_w)//2, (SCREEN_HEIGHT - overlay_h)//2))
        
        center_x = SCREEN_WIDTH // 2
        draw_text(screen, "CONFIGURATION DE LA PARTIE", center_x, 250, title_font, (255, 215, 0), center=True)
        draw_text(screen, "Nom de votre entreprise :", center_x, 380, font_med, center=True)
        
        # Champ de saisie
        input_rect = pygame.Rect(center_x - 250, 430, 500, 60)
        pygame.draw.rect(screen, (50, 50, 50), input_rect, border_radius=10)
        cursor = "|" if (pygame.time.get_ticks() // 500) % 2 == 0 else ""
        draw_text(screen, user_name + cursor, center_x - 235, 442, font_med)
        
        # Sélection tours
        draw_text(screen, "Durée du mandat (tours) :", center_x, 550, font_med, center=True)
        for i, val in enumerate([10, 15, 20]):
            bx = (center_x - 225) + (i * 175)
            color = (0, 150, 255) if selected_turns == val else (80, 80, 80)
            rect = pygame.Rect(bx, 610, 120, 60)
            pygame.draw.rect(screen, color, rect, border_radius=10)
            draw_text(screen, str(val), rect.centerx, rect.centery - 15, font_bold, center=True)
        
        draw_text(screen, "Appuyez sur ENTRÉE pour commencer", center_x, 750, font_small, (180, 180, 180), center=True)

        pygame.display.flip()
        clock.tick(60)