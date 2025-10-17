import numpy as np
import cv2

img = cv2.imread('/home/souro/Documents/iiest/MTECH PROJECT/clock1.jpg',0)
laplacian = cv2.Laplacian(img,cv2.CV_64F)
sobelx = cv2.Sobel(img,cv2.CV_64F,1,0,ksize=5)
sobely = cv2.Sobel(img,cv2.CV_64F,0,1,ksize=5)

cv2.namedWindow('image1',cv2.WINDOW_NORMAL)
cv2.namedWindow('image2',cv2.WINDOW_NORMAL)
cv2.namedWindow('image3',cv2.WINDOW_NORMAL)
cv2.imshow('image1',laplacian)
cv2.imshow('image2',sobelx)
cv2.imshow('image3',sobely)
cv2.waitKey(0)
cv2.destroyAllWindows()


