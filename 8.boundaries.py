from ursina import *


speed1 = 0.1
speed2 = 0.1

def update():
    global speed1,speed2

    cube1.x += speed1
    cube2.x += -speed2

    
    if abs(cube1.x) >= 5:
        speed1 = speed1 *-1
    
    if abs(cube2.x) >= 3:
        speed2 = speed2 *-1
    


app = Ursina()

cube1 = Entity(model="cube",Scale=1.5,color=color.red)
cube2 = Entity(model="cube",Scale=1.5,color=color.green)

app.run()