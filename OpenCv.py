import cv2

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

"""print("Blue shape:", B.shape)
print("Green shape:", G.shape)
print("Red shape:", R.shape)

cv2.imshow("Blue Channel", B)
cv2.imshow("Green Channel", G)
cv2.imshow("Red Channel", R)"""

rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
cv2.imshow("RGB" , rgb)

cv2.waitKey(0)
cv2.destroyAllWindows()