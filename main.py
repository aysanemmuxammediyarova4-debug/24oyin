import pygame
import random
import sys

# Pygame-ni ishga tushirish
pygame.init()

# Ekran o'lchamlari
WIDTH, HEIGHT = 500, 600
GRID_SIZE = 40
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Yo'lchi Quyon (Crossy Road)")

# Ranglar
GRASS_COLOR = (46, 204, 113)
ROAD_COLOR = (50, 50, 60)
PLAYER_COLOR = (241, 196, 15)
CAR_COLORS = [(231, 76, 60), (155, 89, 182), (52, 152, 219), (230, 126, 34)]
WHITE = (255, 255, 255)
LINE_COLOR = (241, 196, 15)

clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 24, bold=True)

class Car:
    def __init__(self, y, speed, direction):
        self.w = random.randint(50, 70)
        self.h = 30
        self.y = y
        self.speed = speed * direction
        self.color = random.choice(CAR_COLORS)
        self.x = -self.w if direction > 0 else WIDTH

    def update(self):
        self.x += self.speed

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, (self.x, self.y + 5, self.w, self.h), border_radius=4)

def reset_game():
    player_x = WIDTH // 2 - GRID_SIZE // 2
    player_y = HEIGHT - GRID_SIZE
    score = 0
    max_y = player_y
    return player_x, player_y, score, max_y, False

player_x, player_y, score, max_y, game_over = reset_game()

# Yo'l va Avtomobillar sozlamalari
lanes = []
for y in range(80, HEIGHT - 80, GRID_SIZE):
    if random.random() > 0.3: # 70% ehtimollik bilan yo'l bo'ladi
        speed = random.randint(3, 7)
        direction = random.choice([-1, 1])
        lanes.append({"y": y, "speed": speed, "dir": direction, "cars": []})

spawn_timer = 0

while True:
    screen.fill(GRASS_COLOR)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if not game_over:
                if event.key == pygame.K_UP and player_y > 0:
                    player_y -= GRID_SIZE
                elif event.key == pygame.K_DOWN and player_y < HEIGHT - GRID_SIZE:
                    player_y += GRID_SIZE
                elif event.key == pygame.K_LEFT and player_x > 0:
                    player_x -= GRID_SIZE
                elif event.key == pygame.K_RIGHT and player_x < WIDTH - GRID_SIZE:
                    player_x += GRID_SIZE

                # Ochkoni hisoblash (Faqat oldinga yurganda o'sadi)
                if player_y < max_y:
                    score += 10
                    max_y = player_y

            elif event.key == pygame.K_r and game_over:
                player_x, player_y, score, max_y, game_over = reset_game()

    # Mashinalarni yaratish
    spawn_timer += 1
    if spawn_timer % 30 == 0:
        for lane in lanes:
            if random.random() < 0.4:
                lane["cars"].append(Car(lane["y"], lane["speed"], lane["dir"]))

    # Yo'llarni va Mashinalarni chizish
    player_rect = pygame.Rect(player_x + 5, player_y + 5, GRID_SIZE - 10, GRID_SIZE - 10)

    for lane in lanes:
        # Yo'l asfaltini chizish
        pygame.draw.rect(screen, ROAD_COLOR, (0, lane["y"], WIDTH, GRID_SIZE))
        pygame.draw.line(screen, LINE_COLOR, (0, lane["y"]), (WIDTH, lane["y"]), 1)

        for car in lane["cars"][:]:
            car.update()
            car.draw(screen)

            # To'qnashuvni tekshirish
            car_rect = pygame.Rect(car.x, car.y + 5, car.w, car.h)
            if car_rect.colliderect(player_rect):
                game_over = True

            # Ekrondan chiqqan mashinalarni o'chirish
            if car.x > WIDTH + 100 or car.x < -100:
                lane["cars"].remove(car)

    # O'yinchini (Quyonni) chizish
    pygame.draw.rect(screen, PLAYER_COLOR, (player_x + 5, player_y + 5, GRID_SIZE - 10, GRID_SIZE - 10), border_radius=6)

    # Marra (Marraga yetsangiz qayta pastdan boshlaysiz)
    if player_y <= 0:
        player_y = HEIGHT - GRID_SIZE
        max_y = player_y

    # Panel
    score_text = font.render(f"Ochko: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    if game_over:
        msg = font.render("AVARIYA! Qayta boshlash: 'R'", True, (231, 76, 60))
        screen.blit(msg, (WIDTH // 2 - msg.get_width() // 2, HEIGHT // 2))

    pygame.display.flip()
    clock.tick(60)