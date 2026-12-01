import numpy as np
from PIL import Image

image = Image.open("bicycle.jpg").convert("RGB")
Image_array = np.array(image , dtype=np.float32)

height , width = Image_array.shape[:2]

top = int(0.3 * height)
bottom = int(0.7 * height)

left = int(0.3 * width)
right = int(0.7 * width)

cropped_array = Image_array[top:bottom, left:right].astype(np.uint8)
cropped_image = Image.fromarray(cropped_array)
c_height , c_width = cropped_array.shape[:2]
print(c_height,c_width)
cropped_image.save("Cropped_center.jpg")
