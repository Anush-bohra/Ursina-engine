# camera.postion = (0,0,0) is we are inside the object Therefore we will not see the cube
from ursina import *

app = Ursina()

cube = Entity(model="cube",Scale=1.5,color=color.rgb(10/255,200/255,0))


camera.position=(0,2,-10)

app.run()