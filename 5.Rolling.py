from ursina import *

app = Ursina()
def update():
    cube.x += 0.01
    cube.rotation_z += 0.4


cube = Entity(model="cube",color=color.rgb(100,100,0))
app.run()