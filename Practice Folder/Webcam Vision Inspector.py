import cv2
import numpy as np

cap = cv2.VideoCapture(0)
ret , frame = cap.read()
if ret == True:
    print("Data Type : ", frame.dtype)
    print("Shape : " , frame.shape)

    cv2.imshow("Frame", frame)
    cv2.waitKey(0)
cap.release()
cv2.destroyAllWindows()