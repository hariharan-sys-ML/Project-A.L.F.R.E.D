import cv2
import numpy as np

cap = cv2.VideoCapture(0)
ret , frame = cap.read()
if ret :
    print("BGR value:", frame[300, 200])
    B = frame[:,:,0]
    G = frame[:,:,1]
    R = frame[:,:,2]

    cv2.imshow("Frame B", B)
    cv2.imshow("Frame G", G)
    cv2.imshow("Frame R", R)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
cap.release()