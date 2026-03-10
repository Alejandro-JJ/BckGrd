import matplotlib.pyplot as plt
import matplotlib
matplotlib.use("Qt5Agg")
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image

# Helper funcs
def hex_to_rgb(hex):
    hex = hex.strip('#')
    return tuple(int(hex[i:i+2], 16) for i in (0, 2, 4))

def blur(img, sigma=5):
    blurred = np.zeros_like(img)
    for c in range(3):  # apply per channel
        blurred[:, :, c] = gaussian_filter(img[:, :, c], sigma=sigma)
    return blurred

# Nice palette taken from Color
colors_hex = {'purple': '#845ec2',
          'black': '#4b4453',
          'grey': '#b0a8b9',
          'red': '#c34a36',
          'salmon': '#ff8066',
          'teal': '#4e8397'}

# Convert dictionary
colors_rgb = {}
for key in colors_hex.keys():
    colors_rgb[key] = hex_to_rgb(colors_hex[key])

# Radii for circles
minR, maxR = 100, 500


def generateAndSave(HEIGHT=1080, WIDTH=1920, SIGMA=0, DARKEN=1):
    # Canvas
    img = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)
    # Helper coords for mask
    y, x = np.meshgrid(np.arange(0, HEIGHT),
                   np.arange(0, WIDTH),
                    indexing='ij')
    img[:] = colors_rgb['black']

    # Generate some random circles
    nCircles = 3
    tints = list(colors_rgb.keys())
    tints.remove('black')

    for _ in range(nCircles):
        cy, cx = np.random.randint(0, HEIGHT), np.random.randint(0, WIDTH)
        radius = np.random.randint(minR, maxR)
        # Fill circles
        mask = (x - cx)**2 + (y - cy)**2 <= radius**2
        # Pick random
        tint = np.random.choice(tints)
        img[mask] = colors_rgb[tint]

    # Blur
    blurred = blur(img, sigma=SIGMA)

    # Darken
    darkened= (img * DARKEN).astype(np.uint8)

    #plt.imshow(blurred)
    #plt.tight_layout()
    #plt.show()
    rand_name = ''.join(np.random.choice(list('0123456789'), 8))+'.png'
    Image.fromarray(darkened).save(rand_name)

if __name__ == '__main__':
    generateAndSave(DARKEN=0.7)
