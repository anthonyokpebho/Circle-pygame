import pgzrun,random,pyautogui
WIDTH,HEIGHT=pyautogui.size()
TITLE="DBZ"
w,h=WIDTH,HEIGHT
print(-h)
GameState="start"
Lives=3
Points=0
Speed=5
Frequency=10
Chidori=[]
Lizards=[]


ultragoku=Actor("ultragoku")
ultragoku.pos=(1366,h/2)

def draw():
    screen.clear()
    ultragoku.draw()
    screen.draw.text(str(Lives),(50,50),fontsize=30)
    for i in Lizards:
        i.draw()
    for i in Chidori:
        i.draw()
def update():
    global Lives
    for i in Lizards:
        i.x+=Speed
        if i.x>w:
            Lizards.remove(i)
        if ultragoku.colliderect(i):
            Lizards.remove(i)
            Lives-=1

    for i in Chidori: 
        i.x-=Speed
        if i.x<0:
           Chidori.remove(i)    
        for k in Lizards:
            if i.colliderect(k):
                Lizards.remove(k)
                Chidori.remove(i)




def on_key_down(key):
    if key==keys.RIGHT:
        ultragoku.x+=60
        if ultragoku.x>w:
            ultragoku.x=0
    if key==keys.LEFT:
        ultragoku.x-=60
        if ultragoku.x<0:
            ultragoku.x=w
    if key==keys.UP:
        ultragoku.y-=60
    if key==keys.DOWN:
        ultragoku.y+=60
    if key==keys.SPACE:
        energyblast=Actor("energyblast")
        energyblast.pos=ultragoku.x+40,ultragoku.y
        Chidori.append(energyblast)


def cellinator():
    cell=Actor("cell")
    cell.pos=-20,random.randint(0,h)
    Lizards.append(cell)  

clock.schedule_interval(cellinator,5.0)


pgzrun.go()