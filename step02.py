import pygame
import sys
import random

pygame.init()

# 창 크기
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Step2 - Falling Key")
clock = pygame.time.Clock()

FONT = pygame.font.SysFont(None, 72)

TARGET_KEYS = ['D', 'F', 'J', 'K']
LANES = [50, 150, 250, 350]

key_y = -100
key_x = random.choice(LANES)
key_char = random.choice(TARGET_KEYS)
fall_speed = 5

def reset_key() :
    global key_y, key_x, key_char
    key_y = -100
    key_x = random.choice(LANES)
    key_char = random.choice(TARGET_KEYS)

while True:
    # 이벤트 처리 (창 닫기)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()     

    # 배경 (검정)
    screen.fill((0, 0, 0))

    # 키 네모 그리기
    pygame.draw.rect(screen, (255, 255, 255), (key_x - 25, key_y, 50, 50))
    text = FONT.render(key_char, True, (0, 0, 0))
    screen.blit(text, (key_x - 20, key_y))

    # 아래로 떨어뜨리기
    key_y += fall_speed

    # 화면 아래로 나가면 다시 위에서 생성
    if key_y > HEIGHT : 
        reset_key()

    # 화면 업데이트
    pygame.display.update()
    clock.tick(60)  # 1초에 60번 실행