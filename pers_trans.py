import numpy as np
import cv2
cap = cv2.VideoCapture(0)

while True:
    _, img = cap.read()
    '''
    cv2.circle(img,(160,200),5,(0,0,255),-1)
    cv2.circle(img,(300,200),5,(0,0,255),-1)
    cv2.circle(img,(60,400),5,(0,0,255),-1)
    cv2.circle(img,(400,400),5,(0,0,255),-1)
    '''
    pts1 = np.float32([[160,200],[300,200],[60,400],[400,400]])
    pts2 = np.float32([[60,200],[400,200],[60,400],[400,400]])
    M = cv2.getPerspectiveTransform(pts1,pts2)
    result = cv2.warpPerspective(img,M,(640,480))
    cv2.namedWindow('image',cv2.WINDOW_NORMAL)
    cv2.namedWindow('result',cv2.WINDOW_NORMAL)
    cv2.imshow('image',img)
    cv2.imshow('result',result)
    k = cv2.waitKey(5) & 0xFF
    if k==27:
     break
cv2.destroyAllWindows()
cap.release()
