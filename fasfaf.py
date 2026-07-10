import pygame as p

p.init()
a = p.display.set_mode((640, 480))
p.display.set_caption("My first game screen")

b = p.Rect(245, 190, 150, 100)
c = p.font.SysFont(None, 30).render("Text", True, (255, 255, 255))
d = True

while d:
    for e in p.event.get():
        if e.type == p.QUIT:
            d = False

    a.fill((0, 0, 0))
    p.draw.rect(a, (255, 0, 0), b)
    a.blit(c, (10, 10))
    p.display.flip()

p.quit()
