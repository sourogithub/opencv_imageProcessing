import numpy as np
import cv2
from matplotlib import pyplot as plt

img = cv2.imread('/home/souro/Documents/iiest/MTECH PROJECT/IMG_20181210_114659.jpg',0)
img = cv2.medianBlur(img,5) 
ret,th1 = cv2.threshold(img,127,255,cv2.THRESH_BINARY)
th2 = cv2.adaptiveThreshold(img,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY,625,2)
th3 = cv2.adaptiveThreshold(img,255,cv2.ADAPTIVE_THRESH_GAUSSIAN_C,cv2.THRESH_BINARY,625,2)
cv2.namedWindow('image',cv2.WINDOW_NORMAL)
cv2.namedWindow('th1',cv2.WINDOW_NORMAL)
cv2.namedWindow('th2',cv2.WINDOW_NORMAL)
cv2.namedWindow('th3',cv2.WINDOW_NORMAL)

cv2.imshow('image',img)
cv2.imshow('th1',th1)
cv2.imshow('th2',th2)
cv2.imshow('th3',th3)

cv2.waitKey(0)
cv2.destroyAllWindows()

