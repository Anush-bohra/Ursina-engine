from ursina import *

def update():
    cube.rotation_x += 0.1
    cube.rotation_y += 0.1
    cube.rotation_z += 0.1

app = Ursina()

cube = Entity(model="cube",
               color = color.rgb(200,0,0),
               )

app.run()