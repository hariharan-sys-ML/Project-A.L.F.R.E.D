import cv2

image = cv2.imread("bicycle.jpg")
if image is None:
    print("Image not found!")
    exit()
cv2.imshow("Original", image)
print("Shape : ", image.shape)


H , W = image.shape[0] , image.shape[1]
image2 = cv2.resize(image ,( W//2 , H//2 ))
print("Resized image size : ", image2.shape)

B = image2[:,:,0]
G = image2[:,:,1]
R = image2[:,:,2]

print("B : ", B)
print("G : ", G)
print("R : ", R)


cv2.imshow("Original", cv2.cvtColor(image2 , cv2.COLOR_BGR2RGB))
cv2.waitKey(0)
cv2.destroyAllWindows()