# def update():
#moving object in x ,y and z Direction 

from ursina import *

def update():
    cube.x += 0.01
    cube.y += 0.01
    cube.z += 0.03

app = Ursina()

cube = Entity(model="cube",color=color.rgb(200,200,0) , Scale=2)


app.run()