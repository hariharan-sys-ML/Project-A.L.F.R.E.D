import numpy as np
from PIL import Image

image = Image.open("bicycle.jpg")
Image_array = np.array(image ,dtype = np.float32)

mask1 = Image_array[:,:,0] > 150
mask2 = Image_array[:,:,1] < 100

print("Matching pixels:", (mask1 & mask2).sum())

hidden_array = np.zeros_like(Image_array).astype(np.uint8)
hidden_array[mask1 & mask2] = Image_array[mask1 & mask2]
hidden_image = Image.fromarray(hidden_array)
hidden_image.show()