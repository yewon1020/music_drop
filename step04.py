import pygame
import sys
import random
from pathlib import Path

pygame.init()

# 창 크기
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Step4 - Score & Lives")
clock = pygame.time.Clock()

FONT = pygame.font.SysFont(None, 72)
score_font = pygame.font.SysFont(None, 36)

TARGET_KEYS = ['D', 'F', 'J', 'K']
LANES = [50, 150, 250, 350]

key_y = -100
key_x = random.choice(LANES)
key_char = random.choice(TARGET_KEYS)
fall_speed = 8
score = 0
lives = 5

BASE_DIR = Path(__file__).resolve().parent
SOUND_DIR = BASE_DIR / 'sound'
hit_sound = pygame.mixer.Sound(str(SOUND_DIR / "check.wav"))

def reset_key() :
    global key_y, key_x, key_char
    key_y = -100
    key_x = random.choice(LANES)
    key_char = random.choice(TARGET_KEYS)

def show_game_over() :
    screen.fill((0, 0, 0))
    text = FONT.render("Game Over", True, (255, 0, 0))
    screen.blit(text, (WIDTH // 2 - 120, HEIGHT // 2 - 40))
    pygame.display.update()
    pygame.time.wait(3000)
    pygame.quit()
    sys.exit()    

while True:
    # 이벤트 처리 (창 닫기)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()  

        # 키보드 누른 순간 체크
        if event.type == pygame.KEYDOWN :
            # 키가 빨간줄 근처에 있을 때만 판정(450~520)
            if 450 < key_y < 520 :
                # 누른 키 == 타겟 키 ?
                if event.unicode.upper() == key_char :
                    score += 1
                    hit_sound.play()
                    reset_key()       

    # 배경 (검정)
    screen.fill((0, 0, 0))

    # 키 네모 그리기
    pygame.draw.rect(screen, (255, 255, 255), (key_x - 25, key_y, 50, 50))
    text = FONT.render(key_char, True, (0, 0, 0))
    screen.blit(text, (key_x - 20, key_y))

    # 판정선(빨간 줄)
    pygame.draw.line(screen, (255, 0, 0), (0, 500), (WIDTH, 500), 3)

    # 점수, 목숨 표시
    score_text = score_font.render(f"Score: {score}", True, (255, 255, 255))
    lives_text = score_font.render(f"Lives: {lives}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))
    screen.blit(lives_text, (10, 50))

    # 아래로 떨어뜨리기
    key_y += fall_speed

    # 놓치면 목숨 감소
    if key_y > HEIGHT : 
        lives -= 1
        if lives <= 0 :
            show_game_over()
        reset_key()

    # 화면 업데이트
    pygame.display.update()
    clock.tick(60)  # 1초에 60번 실행