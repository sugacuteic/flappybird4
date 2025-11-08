import pygame, os, pyautogui, random
from pygame.locals import *
pygame.init()
pygame.font.init()
pygame.mixer.init() #mixer is used for sound
# print(pyautogui.size())
WIDTH, HEIGHT = pyautogui.size()
sw, sh = WIDTH // 12, HEIGHT // 12
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("flappy bird")
ground = pygame.transform.scale(pygame.image.load("flappybord-assets-main\ground.png"), (WIDTH * 1.5, HEIGHT / 4))
bg = pygame.transform.scale(pygame.image.load("flappybord-assets-main/bg.png"), (WIDTH * 1.5, HEIGHT * 3 / 4))
groundpose = 0
scroll = 4
flying = True
gameover = False
pipegap = 200
pipefrequency = 2000
lastpipe = pygame.time.get_ticks() - pipefrequency 
score = 0
pastpipe = False

class Pipe(pygame.sprite.Sprite):
    def __init__(self,x,y,pos):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("flappybord-assets-main\pipe.png")
        self.rect = self.image.get_rect()
        if pos == "top":
            self.image = pygame.transform.flip(self.image, False, True)
            self.rect.bottomleft = [x, y - pipegap // 2]
        if pos == "bottom":
            self.rect.topleft = [x, y + pipegap // 2]
    def update(self):
        print(self.rect.x)
        self.rect.x -= scroll
        if self.rect.x < 0:
            self.kill()
       
            

class Bird(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.images = []
        for i in range(3):
            self.images.append(pygame.image.load(f'flappybord-assets-main/bird{i + 1}.png'))
            
        self.image = self.images[0]
        self.rect = self.image.get_rect()
        self.index = 0
        self.counter = 0
        self.rect.y = HEIGHT / 2
        self.rect.x = 60
        self.velocity = 0
    def update(self):
        if flying:
            self.velocity += 0.5
            # print(self.velocity, self.rect.y)
            if self.velocity >= 8:
                self.velocity = 8
            if self.rect.bottom < HEIGHT*3/4:
                self.rect.y += self.velocity
        if not gameover:
            if pygame.mouse.get_pressed()[0] == 1:
                self.velocity = -10
            
            self.image = self.images[self.index]
            self.counter += 1
            # print(self.index)
            flap_cooldown = 20
            if self.counter > flap_cooldown:
                self.counter = 0
                if self.index < 3:
                    self.index += 1
                if self.index == 3:
                    self.index = 0
            if self.rect.top < 0:
                self.rect.top = 0
    
group = pygame.sprite.Group()
flappy = Bird()
group.add(flappy)

pipegroup = pygame.sprite.Group()

while True:
    screen.blit(bg, (groundpose, 0))
    screen.blit(ground, (groundpose, HEIGHT - HEIGHT / 4))
    group.draw(screen)
    pipegroup.draw(screen)
    pipegroup.update()
    # print(gameover)
    # keys = pygame.key.get_pressed()
    if flying and not gameover:
        timenow = pygame.time.get_ticks()
        print(timenow)
        if timenow > lastpipe + pipefrequency:
            print("hello")
            pipeheight = random.randint(-100, 100)
            bpipe = Pipe(WIDTH, HEIGHT // 2 + pipeheight, "bottom")
            tpipe = Pipe(WIDTH, HEIGHT // 2 + pipeheight, "top")
            pipegroup.add(bpipe)
            pipegroup.add(tpipe) 
            lastpipe = timenow
        flappy.update()
        groundpose -= scroll
        if groundpose <= -400:
            groundpose = 0
    
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            exit(0)
    
    
    pygame.display.update()