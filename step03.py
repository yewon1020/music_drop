import pygame
import sys
import random

pygame.init()

# 창 크기
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Step3 - Hit Line")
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

        # 키보드 누른 순간 체크
        if event.type == pygame.KEYDOWN :
            # 키가 빨간줄 근처에 있을 때만 판정(450~520)
            if 450 < key_y < 520 :
                # 누른 키 == 타겟 키 ?
                if event.unicode.upper() == key_char :
                    print("Good!")
                    reset_key()       

    # 배경 (검정)
    screen.fill((0, 0, 0))

    # 키 네모 그리기
    pygame.draw.rect(screen, (255, 255, 255), (key_x - 25, key_y, 50, 50))
    text = FONT.render(key_char, True, (0, 0, 0))
    screen.blit(text, (key_x - 20, key_y))

    # 판정선(빨간 줄)
    pygame.draw.line(screen, (255, 0, 0), (0, 500), (WIDTH, 500), 3)

    # 아래로 떨어뜨리기
    key_y += fall_speed

    # 화면 아래로 나가면 다시 위에서 생성
    if key_y > HEIGHT : 
        reset_key()

    # 화면 업데이트
    pygame.display.update()
    clock.tick(60)  # 1초에 60번 실행