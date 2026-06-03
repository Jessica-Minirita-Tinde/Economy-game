import pygame
import sys
from company import Company
from events import random_event
from menu import render_menu
from questions import render_event_box

# --- CONFIGURATION ---
pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 1920, 1080 
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) 
pygame.display.set_caption("Business Tycoon Manager - Full Screen Mode")
clock = pygame.time.Clock()

font_small = pygame.font.SysFont("Arial", 24)
font_med = pygame.font.SysFont("Arial", 28)
font_bold = pygame.font.SysFont("Arial", 30, bold=True)
title_font = pygame.font.SysFont("Arial", 50, bold=True)

STATE_MENU = "MENU"
STATE_GAME = "GAME"
STATE_GAMEOVER = "GAMEOVER"
game_state = STATE_MENU

# --- ASSETS ---
try:
    IMG_BG = pygame.transform.scale(pygame.image.load("assets/background.jpg"), (SCREEN_WIDTH, SCREEN_HEIGHT))
    IMG_PLAYER = pygame.image.load("assets/perso.png")
    IMG_RIVAL = pygame.image.load("assets/concu.png")
except:
    IMG_BG = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT)); IMG_BG.fill((30, 30, 30))
    IMG_PLAYER = pygame.Surface((200, 300)); IMG_PLAYER.fill((0, 255, 0))
    IMG_RIVAL = pygame.Surface((200, 300)); IMG_RIVAL.fill((255, 0, 0))

# --- VARIABLES ---
user_name = ""
selected_turns = 10
company = None
current_event = None
rival_x = SCREEN_WIDTH + 300 
rival_target_x = SCREEN_WIDTH - 450 
button_rects = []

def draw_text(text, x, y, font_obj, color=(255, 255, 255), center=False):
    img = font_obj.render(text, True, color)
    rect = img.get_rect(topleft=(x, y))
    if center: rect.centerx = x
    screen.blit(img, rect)

def render_game():
    global rival_x, button_rects
    screen.blit(IMG_BG, (0, 0))
    
    if rival_x > rival_target_x: rival_x -= 8
    
    screen.blit(IMG_PLAYER, (150, SCREEN_HEIGHT - 450))
    screen.blit(IMG_RIVAL, (rival_x, SCREEN_HEIGHT - 450))

    pygame.draw.rect(screen, (15, 15, 15, 240), (0, 0, SCREEN_WIDTH, 80))
    stats_txt = f"{company.name} | Tour {company.turn}/{selected_turns} | 💰 {company.argent} | ⭐ {company.popularite} | 📈 {company.marche} | 👥 {company.employes}"
    draw_text(stats_txt, SCREEN_WIDTH//2, 22, font_med, (255, 255, 255), center=True)

    # CORRECTION : On récupère les rects ici
    button_rects = render_event_box(screen, SCREEN_WIDTH, font_bold, font_med, font_small, selected_turns, current_event, company)

# --- BOUCLE PRINCIPALE ---
running = True
while running:
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            running = False

        elif game_state == STATE_GAME and event.type == pygame.MOUSEBUTTONDOWN:
            # Cette boucle fonctionne maintenant car button_rects est mis à jour à chaque frame
            for rect, choice in button_rects:
                if rect.collidepoint(event.pos):
                    choice.apply(company)
                    company.turn += 1
                    company.process_pending_effects()
                    lost, _ = company.is_bankrupt()
                    if lost or company.turn > selected_turns:
                        game_state = STATE_GAMEOVER
                    else:
                        current_event = random_event()

    if game_state == STATE_MENU:
        user_name, selected_turns = render_menu(screen)
        company = Company(user_name)
        current_event = random_event()
        game_state = STATE_GAME
    elif game_state == STATE_GAME:
        render_game()
    elif game_state == STATE_GAMEOVER:
        screen.fill((10, 10, 10))
        draw_text("BILAN DE FIN DE MANDAT", SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 50, title_font, center=True)
        draw_text("Cliquez n'importe où pour quitter", SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 50, font_med, center=True)
        if any(e.type == pygame.MOUSEBUTTONDOWN for e in events): running = False

    pygame.display.flip()
    clock.tick(60)

pygame.quit()