from ursina import *
import math

app = Ursina()

# --- Window Layout Setup ---
window.fullscreen = True
window.color = color.black

# Reference grid and center marker
grid = Entity(model=Grid(30, 30), rotation_x=90, scale=15, color=color.dark_gray)
center_cube = Entity(model='cube', color=color.red, scale=0.5)

# --- Orbital Camera Variables ---
angle_x = 0.0      # Horizontal rotation around the current circle (Left/Right)
angle_y = 30.0     # The vertical angle selecting WHICH circle layer we are on (Up/Down)
distance = 15.0    # The overall radius of the main sphere (Zoom)

move_speed = 100.0  
zoom_speed = 15.0   

# --- FIXED & RESIZED SCREEN TEXT DISPLAY ---
ui_text = Text(
    text='',
    position=(-0.83, 0.45),      # Shifted slightly right to avoid screen edge clipping
    origin=(-0.5, 0.5),         # Anchors layout to its top-left corner
    scale=1.1,                  # Reduced size to look clean, compact, and professional
    color=color.cyan            # Vibrant, retro color
)

def update():
    global angle_x, angle_y, distance
    
    # 1. Inputs for rotation
    if held_keys['left arrow']:
        angle_x -= move_speed * time.dt
    if held_keys['right arrow']:
        angle_x += move_speed * time.dt
    if held_keys['up arrow']:
        angle_y += move_speed * time.dt
    if held_keys['down arrow']:
        angle_y -= move_speed * time.dt

    # Don't let angle_y hit exactly 90 or -90 to prevent the math from collapsing at the poles
    angle_y = clamp(angle_y, -89, 89)

    # 2. Keyboard Inputs for zooming
    if held_keys['='] or held_keys['plus']:
        distance -= zoom_speed * time.dt
    if held_keys['-']:
        distance += zoom_speed * time.dt
            
    distance = clamp(distance, 3.0, 40.0)

    # 3. YOUR CIRCLE MATHEMATICS:
    # Convert angles to radians for Python
    rad_x = math.radians(angle_x)
    rad_y = math.radians(angle_y)

    # Calculate the actual radius of the horizontal circle layer we are currently on
    circle_radius = distance * math.cos(rad_y)

    # Map the position out on that specific layer's circle perimeter
    cam_x = circle_radius * math.sin(rad_x)
    cam_z = -circle_radius * math.cos(rad_x)
    
    # The height (Y) is determined by how far up/down we tilted
    cam_y = distance * math.sin(rad_y)

    # 4. Update camera positions
    camera.position = Vec3(cam_x, cam_y, cam_z)
    
    # --- LOCKED UPRIGHT ORIENTATION ---
    camera.look_at(Vec3(0, 0, 0))
    camera.rotation_z = 0  # Eliminates any structural float roll to keep the grid perfectly flat

    # 5. Normalize displayed angles for readability
    display_theta = angle_x % 360
    if display_theta < 0: 
        display_theta += 360

    # 6. UPDATE SCREEN TEXT
    ui_text.text = (
        f"--- CAMERA STATE ---\n"
        f"Coordinates:\n"
        f"  X: {camera.position.x:6.2f}\n"
        f"  Y: {camera.position.y:6.2f}\n"
        f"  Z: {camera.position.z:6.2f}\n\n"
        f"Spherical Data:\n"
        f"  Radius (Distance): {distance:.2f}\n"
        f"  Horiz  (Theta)   : {display_theta:5.1f}°\n"
        f"  Vert   (Phi/Pitch): {angle_y:5.1f}°"
    )

# 7. Clean mouse wheel scrolling event handler
def input(key):
    global distance
    if key == 'scroll up':
        distance -= 1.5
    if key == 'scroll down':
        distance += 1.5
        
    # Keeps the clamp restrictions clean when scrolling
    distance = clamp(distance, 3.0, 40.0)

app.run()