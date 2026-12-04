import cv2
import numpy as np

cap = cv2.VideoCapture(0)
while True:
    ret , frame = cap.read()
    if ret:
        frame[100:300, 100:400] = [0 , 255 , 0]
        print("BGR at [200,200] : " , frame[200,200])
        cv2.imshow("Frame", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
cv2.destroyAllWindows()
cap.release()