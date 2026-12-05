import pygame
pygame.init()
screen=pygame.display.set_mode((400,300))
done=False

while not done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            done=True
    pygame.draw.rect(screen,(50, 168, 155),pygame.Rect (0,0,100,100),5)
    pygame.draw.rect(screen,(168, 104, 50),pygame.Rect (100,0,60,60))
    pygame.draw.rect(screen,(72, 245, 66),pygame.Rect (200,0,30,30))
    pygame.draw.circle(screen,(50, 168, 155),(160,150),50)
    pygame.draw.circle(screen,(168, 104, 50),(150,100),50,3)
    pygame.display.flip()