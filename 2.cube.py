#model -> cube , circle , etc 
#Color -> color.red or color.rgb(0,0,0)
#position -> (x,y,z)
#Scale_x or Scale_y or Scale_z (size) -> interger value 
#rotation_x or rotation_y or rotation_z-> interger value

from ursina import *

app = Ursina()

cube = Entity(model="cube",
               color=color.rgb(200,200,0),
                 position=(3,2,0),
                   scale_x=2,
                    rotation_x = 10)


app.run()