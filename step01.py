import pygame
import sys

pygame.init()

# 창 크기
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Step1 - Window")
clock = pygame.time.Clock()

while True:
    # 이벤트 처리 (창 닫기)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # 배경 (검정)
    screen.fill((0, 0, 0))

    # 화면 업데이트
    pygame.display.update()
    clock.tick(60)  # 1초에 60번 실행 