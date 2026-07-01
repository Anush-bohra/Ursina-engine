from ursina import *
import random

def update():
    # Divide by 255.0 to get a float value between 0.0 and 1.0
    r = random.randint(0, 255) / 255.0
    g = random.randint(0, 255) / 255.0
    b = random.randint(0, 255) / 255.0

    cube.color = color.rgb(r, g, b)
    

app = Ursina()

cube = Entity(model="cube", color=color.rgb(0, 0, 0), scale=2)

app.run()



#Try wheather this code works on your system
#from ursina import *
#import random

#def update():
 #   r = random.randint(0,255)
 #   g = random.randint(0,255)
 #   b = random.randint(0,255)

 #   cube.color = color.rgb(r,g,b)
    

#app = Ursina()
#cube = Entity(model="cube",color=color.rgb(0,0,0), scale=2)
#app.run()
