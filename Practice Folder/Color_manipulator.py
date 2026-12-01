import numpy as np
from PIL import Image

image = Image.open('bicycle.jpg').convert('RGB')
image_array = np.array(image)
print(image_array[0,0])
image_array[:,:,0] = np.clip((image_array[:,:,0] + 50 ) , 0, 255)
image_array[:,:,2] = np.clip((image_array[:,:,2] - 30 ) , 0, 255)
print(image_array[0,0])

image_change = Image.fromarray(image_array)
image_change.show()
