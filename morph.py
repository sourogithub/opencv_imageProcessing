import cv2
import numpy as np

img = cv2.imread('/home/souro/Documents/iiest/MTECH PROJECT/IMG_20181210_114659.jpg',1)
kernel = np.ones((5,5),np.uint8)
erosion = cv2.erode(img,kernel,iterations = 2)
dilation = cv2.dilate(img,kernel,iterations = 2)
closing = cv2.erode(dilation,kernel,iterations = 2)
opening = cv2.dilate(erosion,kernel,iterations = 2)
gradient = cv2.morphologyEx(img,cv2.MORPH_GRADIENT,kernel) 
cv2.namedWindow('image',cv2.WINDOW_NORMAL)
cv2.namedWindow('image1',cv2.WINDOW_NORMAL)
cv2.namedWindow('image2',cv2.WINDOW_NORMAL)
cv2.imshow('image',gradient)
cv2.imshow('image1',closing)
cv2.imshow('image2',opening)
cv2.waitKey(0)
cv2.destroyAllWindows()
