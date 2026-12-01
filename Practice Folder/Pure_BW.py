import numpy as np
from PIL import Image

image = Image.open("bicycle.jpg").convert("L")
Image_array = np.array(image, dtype=np.float32)

mean = Image_array.mean()

mask = Image_array > mean
bw_array = np.where(mask , 255 , 0).astype(np.uint8)
bw_image = Image.fromarray(bw_array)
bw_image.show()
