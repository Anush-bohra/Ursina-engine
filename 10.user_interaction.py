from ursina import *

#no fluid motion , for every click the value will be updated, if a key is hold then also the value will be updated once   
def input(key):
    if key == 'right arrow':
        box.x += 2
    
    if key == 'left arrow':
        box.x += -2

        
    if key == 'up arrow':
        box.y += 2

        
    if key == 'down arrow':
        box.y += -2

#fluid motion use key (w,s,a,d)        

def update():

    if held_keys['w']:
        box.y += 0.02
    
    if held_keys['s']:
        box.y += -0.02
        
    if held_keys['a']:
        box.x += -0.02
        
    if held_keys['d']:
        box.x += 0.02

    if held_keys['x']:
        box.rotation_x += 0.1
    
    if held_keys['y']:
        box.rotation_y += 0.1
        
    if held_keys['z']:
        box.rotation_z += 0.1
app = Ursina()

box = Entity(model="cube", texture='white_cube',scale=1.5)

app.run()