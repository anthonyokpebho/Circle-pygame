import pygame
pygame.init()

sc=pygame.display.set_mode((1366,768))

class Circle():
    def __init__(self,color,x,y,r):
        self.circle_surf = sc
        self.circle_color = color
        self.x=x
        self.y=y
        self.r=r

    def draw(self):
         pygame.draw.circle(sc,self.circle_color,(self.x,self.y),self.r)
    def grow(self,size):
        pygame.draw.circle(sc,self.circle_color,(self.x,self.y),self.r+size)

c1=Circle("yellow",200,200,200)

while 1:
    c1.draw()
    pygame.display.update()
    for e in pygame.event.get():
        print(e)
        if e.type==pygame.QUIT:
            pygame.quit()
        if e.type==pygame.MOUSEBUTTONDOWN:
            c1.grow(50)
            pygame.display.update()