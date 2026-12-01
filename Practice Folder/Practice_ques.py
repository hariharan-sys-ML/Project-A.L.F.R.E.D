import numpy as np
from PIL import Image

image = Image.open("bicycle.jpg")
image_array = np.array(image, dtype=np.float32)

image_Brightness = image_array.mean(axis=2)
image_b = image_Brightness.sum()
avg = image_b / (image.width * image.height)

brightmask = image_Brightness > avg
darkmask = image_Brightness < avg

print("Total Bright Pixels :" , brightmask.sum())
print("Total Darker pixels :" , darkmask.sum())

print("Percentage of Darker Pixels : ", (darkmask.mean()) * 100)
print("Percentage of Bright Pixels : ", (brightmask.mean()) * 100)
