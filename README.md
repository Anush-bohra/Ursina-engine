# Ursina Engine 3D Progression Sandbox

A structured, step-by-step hands-on guide for learning 3D game development and interactive graphics in Python using the **Ursina Engine**.

Each numbered script introduces core Ursina concepts progressively—starting from initializing a window to advanced camera manipulation, physics collisions, and UI elements.

---

## 📌 Project Architecture & Progression

| File | Core Concept | Ursina Features Covered |
|------|--------------|-------------------------|
| `1.Blank_window.py` | App Initialization | `Ursina()`, `app.run()`, basic window setup |
| `2.cube.py` | 3D Primitives | `Entity(model='cube')`, basic transform properties |
| `3.Moving_object.py` | Frame Updates | The `update()` loop, modifying position over time |
| `4.RotationOfObject.py` | Rotations | Modifying `entity.rotation_x`, `entity.rotation_y`, `entity.rotation_z` |
| `5.Rolling.py` | Combined Kinematics | Simultaneous translation and rotation dynamics |
| `6.ChangingColor.py` | Materials & Colors | `color.rgb()`, dynamic color changes inside `update()` |
| `7.camera.py` | Camera Fundamentals | `camera.position`, `camera.rotation`, `camera.look_at()` |
| `8.boundaries.py` | Movement Constraints | Restricting coordinates using `clamp()` and conditional statements |
| `9.texture.py` | Textures & Input | Applying textures, reading keyboard input with `held_keys` |
| `10.user_interaction.py` | Player Controls | Custom key bindings, smooth movement, input handling |
| `11.collision.py` | Physics & Collision | `collider='box'`, collision detection, raycasting |
| `12.button.py` | User Interface | `Button()`, `on_click` callbacks, screen-space UI |
| `13.camera.py` | Advanced Camera Systems | `EditorCamera()`, Orbit (Arcball) Camera, custom camera controls |

---

## 🚀 Getting Started

### Prerequisites

Ensure **Python 3.10+** is installed on your system.

Install the Ursina Engine using pip:

```bash
pip install ursina
```

---

## ▶️ Running an Example

Navigate to the project directory and run any script:

```bash
python 1.Blank_window.py
```

or

```bash
python 13.camera.py
```

---

## 📚 Learning Path

The scripts are intentionally ordered from beginner to intermediate concepts.

```
Window
   ↓
Entities
   ↓
Movement
   ↓
Rotation
   ↓
Animation
   ↓
Colors
   ↓
Camera
   ↓
Boundaries
   ↓
Textures
   ↓
Input
   ↓
Collision
   ↓
UI
   ↓
Advanced Camera Systems
```

---

## 🛠 Technologies Used

- Python 3
- Ursina Engine
- Panda3D (Backend)

---

## 🎯 Learning Objectives

By completing all examples, you will understand how to:

- Create and manage 3D entities.
- Move and rotate objects in real time.
- Build frame-based animations.
- Work with colors and textures.
- Handle keyboard input.
- Implement collision detection.
- Create interactive UI elements.
- Design multiple camera systems, including Orbit and Editor cameras.

---

## 📄 License

This repository is intended for educational purposes and personal learning.

---

## 🎥 Demos & Previews

| Physics & Collision (`11.collision.py`) | Orbit Camera Controls (`13.camera.py`) |
| :---: | :---: |
| ![Collision Demo](.github/assets/collision_demo.gif) | ![Orbit Camera Demo](.github/assets/orbit_camera_demo.gif) |
