import pygame
import sys
import random


pygame.init()

#window
WIDTH, HEIGHT = 800,400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Super Meowo!!")


#colors RGB
WHITE = (255,255,255)
BLACK = (0,0,0)
RED = (255, 0, 0)
GREY = (192,192,192)

#fonts
font = pygame.font.SysFont(None, 36)

# game state start
game_state = "start"

current_level = 1

#bg
bg1 = pygame.image.load("bg1.png").convert()
bg1 = pygame.transform.scale(bg1, (WIDTH, HEIGHT))
bg2 = pygame.image.load("bg2.png").convert()
bg2 = pygame.transform.scale(bg2, (WIDTH, HEIGHT))
bg3= pygame.image.load("bg3.png").convert()
bg3 = pygame.transform.scale(bg3, (WIDTH, HEIGHT))
bgt = pygame.image.load("bgt.png").convert()
bgt= pygame.transform.scale(bgt, (WIDTH, HEIGHT))

def get_background():
    if current_level == 1:
        return bg1
    elif current_level == 2:
        return bg2
    else:
        return bg3

#images
start_img = pygame.image.load("cat2.png")
start_img= pygame.transform.scale(start_img, (WIDTH//3, HEIGHT//3))

life_lost_img = pygame.image.load("cat_lost.png")
life_lost_img = pygame.transform.scale(life_lost_img, (WIDTH//2.5, HEIGHT//2.5))

defeat_img = pygame.image.load("cat_angel.png")
defeat_img = pygame.transform.scale(defeat_img, (WIDTH//2, HEIGHT//2))

boss_choice_img = pygame.image.load("cat2.png")
boss_choice_img= pygame.transform.scale(boss_choice_img, (WIDTH//4, HEIGHT//4))

hazard_img = pygame.image.load("hazard.png").convert_alpha()
hazard_img = pygame.transform.scale(hazard_img, (25,25))


#reset level
def draw_ui_image(img):
    screen.blit(img, (WIDTH - WIDTH //3 - 10, 10))





#gs playing
boss_intro_start = 0 
boss_fight_start = 0

#starting point
start_x = 100


#endzone

END_ZONE = 400

#boss_choice = False

#lives
lives = 7
max_lives = 7

def set_level(level):
    global level_end_x, boss_zone_start, boss_health
    if level == 1:
        level_end_x = 4000
        boss_health = 10
    elif level == 2:
        level_end_x = 8000
        boss_health = 30
    elif level == 3:
        level_end_x = 10000
        boss_health = 45

    boss_zone_start = level_end_x - 800

platforms = []
treats = []
hazards = []

def generate_level():
    global platforms, treats, hazards
    platforms.clear()
    treats.clear()
    hazards.clear()

    x = 200


    while x < boss_zone_start: #platforms
        width = random.randint(80, 150)
        y = random.randint(180, 300)
        platform = pygame.Rect(x, y, width, 20)
        platforms.append(platform)

        #treats
        if random.random() < 0.4: #70 percent
            tx = platform.x + platform.width // 2
            ty = platform.y - 25
            treats.append(pygame.Rect(tx,ty,20,20))
        
        #hazards
        if random.random() < 0.5: #30 percent
            hx = platform.x + platform.width // 2
            hy = platform.y - 25
            hazards.append(pygame.Rect(hx,hy,25,25))
        x += random.randint(120, 250)
        
set_level(current_level)
generate_level()
platforms.append(pygame.Rect(boss_zone_start - 20,300,200,30))



#player 'meow'
player = pygame.Rect(100,300,40,40) #x, y, width, height
player_velocity_y = 0
gravity = 0.5
jump_strength = -10

cat_img = pygame.image.load("cat.png")
cat_img = pygame.transform.scale(cat_img, (40,40))

boss_spawn_x = 100
boss_spawn_y = 250

player_projectiles = []

#boss (Lord Vacuum)
boss = pygame.Rect(level_end_x - 150,220,60,60)
boss_img = pygame.image.load("boss.png")
boss_img = pygame.transform.scale(boss_img, (80,80))
boss.x = 500
boss.y = 200
boss_alive = True
boss_result_handled =  False
damage_texts = []
#typing
typing_text = " "
typing_index = 0
typing_speed = 2
typing_line = 0

#camera

camera_x = 0




#treats
treat = pygame.Rect(400,300,20,20)
treat_img = pygame.image.load("treat.png").convert_alpha()
treat_img = pygame.transform.scale(treat_img, (25,25))


score = 0

#hazards
hazards = []

for platform in platforms:
    if random.random() < 0.3:
        x = platform.x + platform.width // 2
        y = platform.y - 25
        hazards.append(pygame.Rect(x, y, 25, 25))



def reset_level():
    global player, player_velocity_y, camera_x, treats, hazards, boss_result_handled

    player.x = 100
    player.y = 300
    player_velocity_y = 0

    camera_x = 0
    boss_result_handled = False

    #treats reset
    treats.clear()
    for platform in platforms:
        if random.random() < 0.7: #70 percent
            x = platform.x + platform.width // 2
            y = platform.y - 20
            treats.append(pygame.Rect(x,y,20,20))

    #hazards reset
    hazards.clear()
    for platform in platforms:
    
        if random.random() < 0.3:
            x = platform.x + platform.width // 2
            y = platform.y - 20
            hazards.append(pygame.Rect(x,y, 25,25))

treasure_particles= []

def reset_boss():
    global boss_health, boss_result_handled
    if current_level == 1:
        boss_health = 10
    elif current_level ==2:
        boss_health = 30
    elif current_level == 3:
        boss_health = 45

    boss_result_handled = False


def spawn_treasure_rain():
    for _ in range(8):
        x = random.randint(0, WIDTH)
        y = random.randint(-50,0)
        speed = random.randint(3,8)

        treasure_particles.append({
            "x": x,
            "y": y,
            "speed": speed
        })

def update_treasure():
    for p in treasure_particles[:]:
        p["y"] += p["speed"]
        if p["y"]> HEIGHT:
            treasure_particles.remove(p)

def draw_treasure():
    for p in treasure_particles:
        screen.blit(treat_img, (p["x"], p["y"]))

class Button:
    def __init__(self, text, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
    def draw(self, screen):
        mouse_pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(mouse_pos):
            color = (170,170,170) #RGB
        else:
            color = (120, 120,120)
        
        pygame.draw.rect(screen, color, self.rect, border_radius=15)
        pygame.draw.rect(screen, BLACK, self.rect, 2, border_radius=15)

        #text centered
        text_surf = font.render(self.text, True, BLACK)
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)
        
    def is_clicked(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1: #left mouse button
                if self.rect.collidepoint(event.pos):
                    return True
        return False

#buttons

start_button = Button("START", 300, 270, 200, 50)
fight_button = Button("FIGHT", 300, 230, 200, 50)
back_button = Button("GO BACK", 300, 300, 200, 50)
again_button = Button("TRY AGAIN", 300, 230,200,50)
quit_button = Button("QUIT", 300, 300,200,50)
new_button = Button("NEW", 300, 230, 200, 50)
next_level_button = Button("next LEVEL", 300, 230, 200, 50)

#floor
ground_y = 340

#arena
arena_ground_y = 340
arena_player_x = 200
arena_player_y = 250

boss_intro_texts = {
    1: ["You're about to face Sir Dust-in Vacuum.", "Throw treats at him until his hose is clogged."],
    2: ["Mama already fixed Sir Dus-tin.", "Throw treats at him again."],
    3: ["Mama fixed him again....", "But you can already smell super delicious treats!"]
}

clock = pygame.time.Clock()

# game loop #########################################################################################################################
while True:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        if game_state == "start":
            if start_button.is_clicked(event):
                game_state = "playing"
            
        if game_state == "boss_choice":
            if fight_button.is_clicked(event):
                reset_boss()
                game_state = "boss_intro"
                boss_intro_start = pygame.time.get_ticks()
                typing_text = " "
                typing_index= 0
                typing_line = 0
            if back_button.is_clicked(event):
                game_state = "playing"
                camera_x = level_end_x -WIDTH - 400
        
        if game_state in ["boss_fight"]:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_f:
                    if score > 0:
                        player_projectiles.append(pygame.Rect(player.x +40, player.y,25,25))
                        score -= 1
 
        
        if game_state == "life_lost":
            if again_button.is_clicked(event):
                game_state = "playing"
                reset_level()
            if quit_button.is_clicked(event):
                pygame.quit()
                sys.exit()
        if game_state == "defeat":
            if new_button.is_clicked(event):
                lives = max_lives
                score = 0
                reset_level()
                game_state = "start"
                reset_level()
            if quit_button.is_clicked(event):
                pygame.quit()
                sys.exit()
        if game_state == "win":
            if next_level_button.is_clicked(event):
                current_level += 1
                set_level(current_level)
                generate_level()
                reset_level()
                game_state = "playing"
            if quit_button.is_clicked(event):
                pygame.quit()
                sys.exit()
        if game_state == "treasure":
            if quit_button.is_clicked(event):
                pygame.quit()
                sys.exit()

    #boss danger
    boss_distance = boss.x - camera_x
    danger = 0
    if boss_distance < -2000  and current_level == 1:
        danger= 3
    if boss_distance < -5500 and current_level == 2:
        danger= 3
    if boss_distance < -7500 and current_level == 3:
        danger= 3
    #inputs
    keys = pygame.key.get_pressed()

    if keys[pygame.K_SPACE] and player_velocity_y == 0:
        player_velocity_y = jump_strength
    
    speed = 5
    if game_state != "boss_fight":
        if keys[pygame.K_LEFT]:
            if player.x > 0:
                camera_x -= speed
        if keys[pygame.K_RIGHT]:
            camera_x += speed

    
    if camera_x < 0:
        camera_x = 0
    if camera_x > level_end_x - WIDTH:
        camera_x = level_end_x -WIDTH

    
    if game_state == "start":
        screen.blit(get_background(), ((0,0)))
        draw_ui_image(start_img)

        title = font.render("MEOWO - Welcome back!", True, BLACK)
        screen.blit(title, (250, 150))

        start_button.draw(screen)
        pygame.display.update()

        continue

    #player position

    player_screen_x = 200
    player.x = camera_x + player_screen_x

    #physics
    player_velocity_y += gravity
    player.y += player_velocity_y
    
    #screen
    screen.blit(get_background(), ((0,0)))

    #gamestate life lost

    if game_state == "life_lost":
        screen.blit(get_background(), ((0,0)))
        draw_ui_image(life_lost_img)

        text = font.render("You lost one LIFE.", True, BLACK)
        screen.blit(text, (270,150))

        again_button.draw(screen)
        quit_button.draw(screen)

        pygame.display.update()
        continue


    #gs boss choice
    if game_state == "boss_choice":
        screen.blit(get_background(), ((0,0)))
        draw_ui_image(boss_choice_img)
        info = font.render(f"Treats collected: {score}", True, BLACK)
        info_rect = info.get_rect(center=(WIDTH//2, 175)) 
        screen.blit(info, info_rect)

        fight_button.draw(screen)
        back_button.draw(screen)

        pygame.display.update()
        
        continue
    



    
    #gs boss intro
    if game_state == "boss_intro":
        screen.blit(get_background(), ((0,0)))
        #text
        texts = boss_intro_texts.get(current_level)
        full_text= texts[typing_line]

        if typing_index < len(full_text):
            typing_index += typing_speed
            typing_text= full_text[:typing_index]
        else: 
            if typing_line < len(texts) -1:
                typing_line += 1
                typing_index = 0
        for i in range(typing_line +1):
            line_text= texts[i]
            if i == typing_line:
                line_text= line_text[:typing_index]
            text_surface = font.render(line_text, True, BLACK)
            screen.blit(text_surface, (150,150 + i*50))


        pygame.display.update()

        #pause
        if pygame.time.get_ticks() - boss_intro_start > 4000:
            game_state = "boss_fight"
            boss_fight_start = pygame.time.get_ticks()
        continue

    #gs boss fight
       
    if game_state == "boss_fight":
        screen.blit(get_background(), ((0,0)))
        camera_x = 2701
        player.x = arena_player_x
        player.y = arena_player_y
        boss.x = 500
        boss.y = 200
        boss.y += random.choice([-2, -1, 0, 1, 2])
        screen.blit(boss_img, (boss.x, boss.y))
        screen.blit(cat_img, (arena_player_x, player.y))
        score_text = font.render(f"Treats left: {score}", True, BLACK)
        screen.blit(score_text, (WIDTH -250, 20)) 
        
        for dt in damage_texts[:]:
            dt["y"] -= 1
            dt["timer"] -= 1
            text_surf = font.render(dt["text"], True, RED)
            screen.blit(text_surf, (dt["x"], dt["y"]))

            if dt["timer"] <= 0:
                damage_texts.remove(dt)

        #draw projectile
        for p in player_projectiles[:]:
            p.x += 8
            if p.colliderect(boss): #hit
                r = random.random()

                if r < 0.6:
                    damage = 2
                    
                elif r < 0.8:
                    damage= 1
                else:
                    damage= 3
                boss_health -= damage
                damage_texts.append({
                    "text": f"-{damage}",
                    "x": boss.x +20, 
                    "y": boss.y, "timer":30
                    
                })
                player_projectiles.remove(p)
            elif p.x > WIDTH:
                player_projectiles.remove(p)

        for p in player_projectiles:
            screen.blit(treat_img, (p.x, p.y))

        #HUD

        hp_text = font.render(f"Boss HP: {boss_health}", True, BLACK)
        screen.blit(hp_text, (50,50))

        ammo_text = font.render("Press F for fight", True, BLACK)
        screen.blit(ammo_text, (50,80))

        if boss_health <= 0:
            if current_level == 3:
                game_state="treasure"
            else:
                game_state= "win"

        
        if score <= 0 and boss_health > 0 and not boss_result_handled:
            boss_result_handled = True
            lives -= 1
            if lives <= 0:
                game_state= "defeat"
            else:
                game_state= "life_lost"
        pygame.display.update()
        continue
        
    
    if game_state == "win":
        screen.blit(get_background(), ((0,0)))
        text = font.render(f"Congratulation! Level {current_level} completed!", True, BLACK)
        screen.blit(text, (220,150))
        if current_level < 3:
            next_level_button.draw(screen)
            quit_button.draw(screen)
        else:
            game_state == "treasure"
        pygame.display.update()
        continue
    
    if game_state == "defeat":
        screen.blit(get_background(), ((0,0)))
        draw_ui_image(defeat_img)
        text = font.render("GAME OVER", True, BLACK)
        screen.blit(text, (300, 150))
        new_button.draw(screen)
        quit_button.draw(screen)
        pygame.display.update()
        continue

    if game_state == "treasure":
        screen.blit(bgt, ((0,0)))
        spawn_treasure_rain()
        update_treasure()
        draw_treasure()

        text = font.render("!!!   YOU FOUND THE CAT FOOD TREASURE   !!!", True, BLACK,WHITE)
        screen.blit(text, (120,150))
        quit_button.draw(screen)
        pygame.display.update()
        continue
 


    #ground collision
    if player.bottom >= ground_y:
        player.bottom = ground_y
        player_velocity_y = 0

    #platform collision
    for platform in platforms:
        if player.colliderect(platform):
            #from top
            if player_velocity_y > 0 and player.bottom - platform.top < 20:
                player.bottom = platform.top
                player_velocity_y = 0

     #treat collision
    for treat in treats[:]:
        if player.colliderect(treat):
            score += 1
            treats.remove(treat)
    #hazard collision

    for hazard in hazards[:]:
        if player.colliderect(hazard):
            lives -= 1
            hazards.remove(hazard)

            if lives <=0:
                game_state= "defeat"
            else:
                game_state="life_lost"
            break

    #draw platforms
    if game_state != "boss_fight":
        for platform in platforms:
    # Basic
            pygame.draw.rect(screen, (139, 69, 19),
                (platform.x - camera_x, platform.y, platform.width, platform.height))
    # wood
            for i in range(3):
                    pygame.draw.line(screen, (100, 50, 20),
                    (platform.x - camera_x, platform.y + 5 + i*5),
                    (platform.x - camera_x + platform.width, platform.y + 5 + i*5), 2)

    # draw player
    screen.blit(cat_img, (player_screen_x, player.y))

    #draw boss
    if camera_x > (level_end_x-1400):
        screen.blit(boss_img, (boss.x, boss.y))
    
  


    #draw lives
    for i in range(max_lives):
        color = (255, 215, 0) if i < lives else (160,160,160)
        pygame.draw.circle(screen, color, (30 + i*40, 30), 12)
    


    
    
    #fight
    if boss_alive and camera_x >= boss_zone_start -200 and game_state == "playing":
        game_state = "boss_choice"


    #draw treats
    if game_state != "boss_fight":
        for treat in treats:
            screen.blit(treat_img, (treat.x - camera_x, treat.y))

    #draw hazards
    if game_state != "boss_fight":
        for hazard in hazards:
            screen.blit(hazard_img, (hazard.x - camera_x, hazard.y))
 
    
  #info right side

    score_text = font.render(f"Treats: {score}", True, BLACK)
    screen.blit(score_text, (WIDTH -150, 20)) 

    level_text = font.render(f"Lvl: {current_level}", True, BLACK)
    screen.blit(level_text, (WIDTH -150, 50)) 
#draw boss danger
    if danger > 0:
        dark_overlay= pygame.Surface((WIDTH, HEIGHT))
        dark_overlay.set_alpha(80+ danger*40)
        dark_overlay.fill((0,0,0))
        screen.blit(dark_overlay, (0,0))
        warning = font.render("DANGER - BOSS NEAR", True, (255,50,50))
        screen.blit(warning, (WIDTH//2 - warning.get_width()//2, 30))
    pygame.display.update()