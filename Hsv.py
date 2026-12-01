
from PIL import Image
import numpy as np

original = Image.open("Practice Folder/bicycle.jpg").convert("RGB")
image_array = np.array(original)

hsv_image = original.convert("HSV")
hsv_array = np.array(hsv_image)


H = hsv_array[:, :, 0]
S = hsv_array[:, :, 1]
V = hsv_array[:, :, 2]

green_mask = (
    ( H >= 45 )&
    ( H <= 110)&
    ( S > 50 )&
    ( V > 50 )
)
segment_array = np.zeros_like(hsv_array)
segment_array[green_mask] = image_array[green_mask]
segmented_image = Image.fromarray(segment_array)
segmented_image.show()