#horizontal_gardient
#vertical_gardient
#sky_sunset


from ursina import *

app = Ursina()

def update():
    for cube in cubes:
        cube.rotation_x += 0.1
        cube.rotation_y += 0.1
        cube.rotation_z += 0.1
    

cube1 = Entity(model="cube",scale =0.5,texture="white_cube",rotation_x=45,rotation_y=45)
cube2 = Entity(model="cube",position=(-3,0,0),scale =0.5,texture="brick",rotation_x=45,rotation_y=45)
cube3 = Entity(model="cube",position=(3,0,0),scale =0.5,texture="Radial_gradient",rotation_x=45,rotation_y=45)
cube4 = Entity(model="cube",position=(0,3,0),scale =0.5,texture="Horizontal_gradient",rotation_x=45,rotation_y=45)
cube5 = Entity(model="cube",position=(0,-3,0),scale =0.5,texture="sky_sunset",rotation_x=45,rotation_y=45)


cubes = [cube1 , cube2,cube3,cube4,cube5]

app.run()