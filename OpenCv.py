import cv2
from PIL import Image

image = cv2.imread('Practice Folder/bicycle.jpg')

print(image)
print("Image shape:", image.shape)
print("Image dimensions:", image.ndim)
print("Data type:", image.dtype)


#cv2.imshow('image', image)
#cv2.waitKey(0)
#cv2.destroyAllWindows()

B = image[:, :, 0]
G = image[:, :, 1]
R = image[:, :, 2]

if image is None:
    print("Image Not Found")
else:
    '''h, w = image.shape[:2]
    print(h,w)
    resized = cv2.resize(image,(w//2,h//2) , interpolation = cv2.INTER_LINEAR)
    rgb = cv2.cvtColor(resized , cv2.COLOR_BGR2RGB)
    #cv2.imshow("Image",rgb)
    #Image.fromarray(rgb).show()
    print("Original:", image.shape)
    print("Resized:", resized.shape)
    # cv2.imshow("image", image)
    # cv2.waitKey(0)'''

"""print("Blue shape:", B.shape)
print("Green shape:", G.shape)
print("Red shape:", R.shape)

cv2.imshow("Blue Channel", B)
cv2.imshow("Green Channel", G)
cv2.imshow("Red Channel", R)"""

rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
Image.fromarray(rgb).show()

cv2.waitKey(0)
cv2.destroyAllWindows()