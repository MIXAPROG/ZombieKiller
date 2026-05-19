from pygame import *
from random import randint

# Вікно та Фон
window = display.set_mode((1200, 800))
display.set_caption("Zombie Killer")
background = transform.scale(image.load("military-background2.jpg"), (1200, 800))

# Звуки та Спрайти
mixer.init()
Bullet_png = "pngimg.com_-_bullets_PNG35495.png"
shoot_sound = "GUNShotg_Rifle shot 2 (ID 2854)_BSB.ogg"
player_png = "png-transparent-gun-character-profession-fiction-others-miscellaneous-fictional-character-weapon-thumbnail .png"
Zombie_png = "plants_vs_zombies_hd_target_zombie_by_knockoffbandit_dfb63rk-fullview.png"
victim_png = "imgbin-graphics-illustration-cartoon-running-cartoon-D0DiwGXmgxCNCAZyNh6Eh27L4_t.png"

# Налаштування
FPS = 60
clock = time.Clock()
font.init()
passed = 0
killed = 0
font1 = font.Font(None, 55)
font2 = font.Font(None, 100)

class GameSprite (sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_width, player_heigh, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (player_width, player_heigh))
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
        self.speed = player_speed
    def reset(self):
        window.blit(self.image,(self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_s] and self.rect.y < 600:
            self.rect.y += self.speed
        if keys_pressed[K_w] and self.rect.y > 10:
            self.rect.y -= self.speed

    def fire(self):
        bullet = Bullet(Bullet_png, self.rect.right, self.rect.centery, 30, 40, 15)
        bullets.add(bullet)
        shoot = mixer.Sound(shoot_sound)
        shoot.play()

    def playerHitZombie(playerRect, zombies):
        for z in zombies:
            if playerRect.colliderect(z['rect']):
                return True
        return False

class Zombie(GameSprite):
    def update(self):
        global passed
        self.rect.x -= self.speed
        if self.rect.x < 0:
            self.rect.x = 1200
            self.rect.y = randint(0, 600)
            passed += 1

class Victim(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0 or self.rect.y > 600:
            self.speed = -self.speed
            self.rect.y += self.speed
            self.rect.x = randint(400, 800)

class Buttons():
    def __init__ (self, text, shrift, size, box_color, width, heigh, x, y):
        self.get_pressed = False
        self.shrift = font1
        self.box_color = (255,255,255)
        self.rect = Rect((x, y),(width,heigh))
        self.TextSurface = self.shrift.render(text, True, box_color)
        self.TextRect = self.TextSurface.get_rect(center = self.rect.center)
        self.visible = True
        self.Text_visible = True
    def draw(self):
        if self.visible:
            draw.rect(window, self.box_color, self.rect, border_radius=30)
        if self.Text_visible:
            window.blit(self.TextSurface, self.TextRect)
    def mouse_click(self):
        global Mouse_pos
        Mouse_pos = mouse.get_pos()
        if self.rect.collidepoint(Mouse_pos):
            if mouse.get_pressed()[0]:
                self.get_pressed = True
            else:
                self.get_pressed = False

class Bullet(GameSprite):
    def update(self):
        self.rect.x += self.speed
        if self.rect.x > 1200:
            self.kill()
        if sprite.collide_rect(self, victim):
            global game_over
            game_over = True
        

def Text(text, shrift, surface, x, y):
    textobj = font1.render(text, 1, (0,0,0))
    textrect = textobj.get_rect()
    textrect.topleft = (x, y)
    surface.blit(textobj, textrect)

def player_collide_Zombie(playerRect, zombies):
    for z in zombies:
        if playerRect.colliderect(z.rect):
            return True
    return False

def bullet_collide_Zombie(bullets, zombies):
    global killed
    collided = False
    for b in bullets:
        for z in zombies:
            if sprite.collide_rect(b, z):
                b.kill()
                z.kill()
                collided = True
                killed += 1
        for v in victims:
            if sprite.collide_rect(b, v):
                collided = True
                game_over = True
    return collided

zombies = sprite.Group()
bullets = sprite.Group()
victims = sprite.Group()

player = Player(player_png, 10, 350, 150, 200, 10)

Start_game = 1

Start = Buttons("Start Game", None, 50, (0,0,0), 240, 120, 450, 250)
Exit = Buttons("Exit", None, 50, (0,0,0), 240, 120, 450, 400)


game = True
game_over = False

while game:
    window.blit(background,(0,0))
    for e in event.get():
        if e.type == QUIT:
            game = False
        if e.type == KEYDOWN:
            if e.key == K_SPACE:
                player.fire()
        if e.type == MOUSEBUTTONDOWN and Start_game == 1:
            Start.mouse_click()
            if Start.get_pressed:
                for _ in range(10):
                    y = randint(0, 600)
                    speed = randint(3, 7)
                    zombie = Zombie(Zombie_png, 1000, y, 140, 200, speed)
                    zombies.add(zombie)
                victim = Victim(victim_png, randint(400, 800), randint(0, 600), 150, 200, 5)
                victims.add(victim)
                Start_game = True
                Start.get_pressed = False
                Exit.get_pressed = False
                Start.visible = False
                Exit.visible = False
                Start.Text_visible = False
                Exit.Text_visible = False
                
            Exit.mouse_click()
            if Exit.get_pressed:
                game = False
    if not game_over:
        bullet_collide_Zombie(bullets, zombies)

        Text('Вбито зомбі: ' + str(killed), font1, window, 10, 30)
        Text('Пройдено зомбі: ' + str(passed), font1, window, 10, 70)
        Start.draw()
        Exit.draw()
        player.reset()
        player.update()
        bullets.draw(window)
        bullets.update()
        zombies.draw(window)
        zombies.update()
        victims.draw(window)
        victims.update()

        if player_collide_Zombie(player.rect, zombies):
            game_over = True
        
        if passed == 5 or killed == 10:
            game_over = True

    else:
        if killed == 10:
            game_over_text = font2.render("Ви вийграли", True, (0, 255, 0))
            window.blit(game_over_text, (400, 360))

        else:
            game_over_text = font2.render("Ви програли", True, (255, 0, 0))
            window.blit(game_over_text, (400, 320))
            game_over_text = font2.render("Почати спочатку?", True, (255, 0, 0))
            window.blit(game_over_text, (330, 430))

    display.update()
    clock.tick(FPS) 
