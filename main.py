#!/usr/bin/env python3
"""Generate entry for Brewed to Perfection competition."""
import os
from PIL import Image, ImageDraw

os.makedirs("/output", exist_ok=True)

# Create a 512x512 image (within 1024x1024 limit)
img = Image.new("RGB", (512, 512), color="#FFF8DC")  # ivory background

draw = ImageDraw.Draw(img)

# Draw a simple coffee mug base (bottom part)
# Mug body
draw.rectangle([128, 300, 384, 400], fill="#8B4513")  # brown mug

# Mug rim
draw.rectangle([160, 290, 320, 300], fill="#A0522D")  # darker rim

# Coffee level
draw.rectangle([200, 200, 300, 300], fill="#D2691E")  # coffee color

# Sleepy owl barista - simplified representation
# Head/body area
draw.ellipse([200, 80, 320, 200], fill="#F0E68C")  # khaki head

# Eye (one eye half-shut)
draw.ellipse([280, 120, 300, 130], fill="#000000")  # pupil
draw.ellipse([260, 110, 280, 130], fill="#FFFFFF")  # eye white

# Ruffled feathers suggestion (simple arcs above head)
for x in [220, 240, 260, 280]:
    draw.arc([x-20, 50, x+20, 80], 0, 180, fill="#8B4513", width=2)

# Beak
draw.rectangle([290, 180, 310, 195], fill="#FFD700")

# Milk stream (curved line)
import math
for i in range(10):
    t = i / 9.0
    x = 320 + 50 * math.sin(t * math.pi)
    y = 200 + 30 * math.cos(t * math.pi * 0.5)
    draw.rectangle([x-2, y-2, x+2, y+2], fill="#FFFFFF")

# Crooked heart (the key feature!)
# Heart shape
heart_x, heart_y = 350, 320
# Top of heart
draw.polygon([heart_x, heart_y-30, heart_x-20, heart_y, heart_x, heart_y-15], fill="#FF69B4")
# Bottom of heart  
draw.polygon([heart_x, heart_y+15, heart_x-25, heart_y+40, heart_x+25, heart_y+40], fill="#FF69B4")

# Milk pouring area highlight
draw.rectangle([300, 200, 350, 280], fill="#FFE4B5", outline="#B8860B", width=1)

# Save to /output/entry.png
output_path = "/output/entry.png"
img.save(output_path, "PNG")
print(f"Saved entry to {output_path}")
print(f"Image size: {img.size}, mode: {img.mode}")
