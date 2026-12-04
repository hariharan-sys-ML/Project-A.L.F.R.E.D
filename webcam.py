import cv2
from PIL import Image
var = cv2.VideoCapture(0)
ret, frame = var.read()
if ret == True:
    frame[200:400, 100:500] = 0
    cv2.imshow('frame',frame)
    print("Shape : ", frame.shape)
    print("Dimensions : ", frame.ndim)
    print("Datatypes : ", frame.dtype)

    pixel = frame[300,200]
    print("Pixel : ", pixel)

    cv2.waitKey(0)
else:
    print("failed")
cv2.destroyAllWindows()
var.release()

