import numpy as np
from PIL import Image

image = Image.open("Practice Folder/bicycle.jpg").convert("RGB")
image_array = np.array(image)

print("Image shape:", image_array.shape)
print("Dimensions:", image_array.ndim)
print("Data type:", image_array.dtype)
print("First pixel:", image_array[0, 0])

#increasing Brightness
image_array = np.clip(image_array.astype(np.int32) - 25 , 0, 255).astype(np.uint8)
#increasing contrast
image_array = np.clip(((image_array.astype(np.float32)-128) * 1.5 ) + 128 ,0 , 255).astype(np.uint8)

#image_array[100:350,150:500] = [255,0,0]
New_image = Image.fromarray(image_array)
New_image.save("Bicycle.jpg")

Gimage = Image.open("Practice Folder/bicycle.jpg").convert("L")
Gimage_array = np.array(Gimage)
Thresholding_array = np.where((Gimage_array >= 100) & (Gimage_array <= 200) , 255 , 0).astype(np.uint8)

Thresholding_image = Image.fromarray(Thresholding_array)
Thresholding_image.save("Thresholding.png")

#RGB segmentation
green_mask = (
    (image_array[:, :, 0] < image_array[:,:,1] + 20 ) &
    (image_array[:, :, 1] > 50) &
    (image_array[:, :, 2] < image_array[:,:,1] + 20 )
)

print(green_mask)

segmented_array = np.zeros_like(image_array)
segmented_array[green_mask] = image_array[green_mask]
Green_image = Image.fromarray(segmented_array)

Green_image.save("G_segment.jpg")

#Region of Interest
specific = image_array[100:300 , 100:300]
specific_image = Image.fromarray(specific)
specific_image.save("Sliced_image.jpg")

#Image Masking
mask = np.zeros(image_array.shape[:2], dtype=np.uint8)
print(mask.shape)
mask[ 100:300 , 200:400] = 255
masked_array = np.zeros_like(image_array)
masked_array[mask == 255 ] = image_array[ mask == 255]
mask_image = Image.fromarray(masked_array)
mask_image.save("Masked_Image.jpg")