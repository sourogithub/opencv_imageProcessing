import numpy as np
import cv2

img = cv2.imread('/home/souro/Documents/iiest/MTECH PROJECT/clock1.jpg',1)
imgray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
ret,thresh = cv2.threshold(imgray,170,255,0)
img2,contours,hierarchy = cv2.findContours(thresh,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)

#contourse = np.array(contours, dtype= None)

contour = cv2.drawContours(img,contours,-1,(0,255,0),3)

cv2.namedWindow('image1',cv2.WINDOW_NORMAL)
cv2.namedWindow('image2',cv2.WINDOW_NORMAL)
cv2.namedWindow('contour',cv2.WINDOW_NORMAL)
cv2.imshow('image1',img)
cv2.imshow('image2',imgray)
cv2.imshow('contour',contour)
cv2.waitKey(0)
cv2.destroyAllWindows()


