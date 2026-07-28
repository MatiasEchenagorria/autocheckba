from PIL import Image
import math

# Open the original logo
img = Image.open(r"C:\Users\Familia\.gemini\antigravity-ide\brain\a6e9a312-1f72-4837-a31f-5162c4098198\media__1784756154022.jpg")
img = img.convert("RGBA")

width, height = img.size
cx, cy = width // 2, height // 2

# The metallic ring goes almost to the edge - use 49.5% to include the full silver border
radius = min(width, height) * 0.495

# Create alpha mask - make everything outside the circle transparent
pixels = img.load()
for y in range(height):
    for x in range(width):
        dist = math.sqrt((x - cx) ** 2 + (y - cy) ** 2)
        if dist > radius:
            pixels[x, y] = (0, 0, 0, 0)
        elif dist > radius - 2:
            alpha = max(0, min(255, int(255 * (radius - dist) / 2)))
            r, g, b, a = pixels[x, y]
            pixels[x, y] = (r, g, b, alpha)

# Crop to the circle bounds with a tiny margin
margin = 2
left = max(0, int(cx - radius - margin))
top = max(0, int(cy - radius - margin))
right = min(width, int(cx + radius + margin))
bottom = min(height, int(cy + radius + margin))
img = img.crop((left, top, right, bottom))

# Save as PNG with transparency
output_path = r"c:\Users\Familia\Downloads\Nueva carpeta\autocheck-logo.png"
img.save(output_path, "PNG")
print(f"Saved to {output_path}")
print(f"Size: {img.size}")
