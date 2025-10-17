import numpy as np
import cv2
img = cv2.imread('/home/souro/Documents/iiest/MTECH PROJECT/IMG_20181210_114659.jpg',1)
hsv = cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
lower_blue = np.array([50,240,240])
upper_blue = np.array([70,260,260])

mask = cv2.inRange(hsv,lower_blue,upper_blue)
mask_inv = cv2.bitwise_not(mask)
res = cv2.bitwise_and(img,img,mask= mask_inv)
cv2.namedWindow('image',cv2.WINDOW_NORMAL)
cv2.namedWindow('mask',cv2.WINDOW_NORMAL)
cv2.namedWindow('mask_inv', cv2.WINDOW_NORMAL)
cv2.namedWindow('res',cv2.WINDOW_NORMAL)
cv2.imshow('image',img)
cv2.imshow('mask',mask)
cv2.imshow('mask_inv',mask_inv)
cv2.imshow('res',res)
cv2.waitKey(0)
cv2.destroyAllWindows()

