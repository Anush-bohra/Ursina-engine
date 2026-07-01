#model -> cube , circle , etc 
#Color -> color.red or color.rgb(0,0,0)
#position -> (x,y,z)

from ursina import *

app = Ursina()

cube = Entity(model="cube", color=color.rgb(200,200,0), position=(3,2,0), scale_x=2)


app.run()