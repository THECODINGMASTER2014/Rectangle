import pygame

def main():
    pygame.init()
    screen_width, screen_height = 400, 300
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption("Color Changing Sprite")

    colors = {
        "red": (255, 0, 0),
        "green": (0, 255, 0),
        "blue": (0, 0, 255),
        "yellow": (255, 255, 0),
        "white": (255, 255, 255)
    }
    current_color = colors["white"]

    x, y = 30, 30
    sprite_width, sprite_height = 60,60

    clock = pygame.time.Clock()

    done = False
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
            
        pressed_keys = pygame.key.get_pressed()
        if pressed_keys[pygame.K_LEFT]: x-= 3
        if pressed_keys[pygame.K_RIGHT]: x+= 3
        if pressed_keys[pygame.K_UP]: y-= 3
        if pressed_keys[pygame.K_DOWN]: y+= 3
         
        x = max(0, min(screen_width - sprite_width, x))
        y = max(0, min(screen_height - sprite_height, y))

        if x == 0: current_color = colors["blue"]
        elif x == screen_width - sprite_width: current_color = colors["red"]
        elif y == 0: current_color = colors["green"]
        elif y == screen_height - sprite_height: current_color = colors["yellow"]
        else: current_color = colors["white"]

        screen.fill((0,0,0))
        pygame.draw.rect(screen, current_color, (x, y, sprite_width, sprite_height))
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()