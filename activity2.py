import pygame
pygame.init()
screen=pygame.display.set_mode((400,300))
done=False

while not done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            done=True
    pygame.draw.circle(screen,(50, 168, 155),(160,150),50)
    pygame.draw.circle(screen,(168, 104, 50),(150,100),50,3)
    pygame.display.flip()