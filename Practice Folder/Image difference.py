import numpy as np
from PIL import Image

image = Image.open("picture.jpg").convert("RGB")
Image_array = np.array(image , dtype=np.float32)

image1 = Image.open("picture1.jpg").convert("RGB")
Image_array1 = np.array(image1 , dtype=np.float32)

diff_pixels = abs(Image_array - Image_array1)

#verification
print(Image_array[300,300])
print(Image_array1[300,300])
print(diff_pixels[300,300])

mark = np.any(diff_pixels > 50, axis=2)
diff_array = np.zeros_like(diff_pixels).astype(np.uint8)
diff_array[mark] = diff_pixels[mark]
diff_image = Image.fromarray(diff_array)
diff_image.show()
