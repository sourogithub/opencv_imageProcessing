import numpy as np
import cv2
from matplotlib import pyplot as plt

img = cv2.imread('/home/souro/Documents/iiest/MTECH PROJECT/IMG_20181210_114659.jpg',1)

kernel = np.ones((250,250),np.float32)/62500
result = cv2.filter2D(img,0,kernel)

cv2.namedWindow('original',cv2.WINDOW_NORMAL)
cv2.namedWindow('smoothing',cv2.WINDOW_NORMAL)
cv2.imshow('original',img)
cv2.imshow('smoothing',result)

cv2.waitKey(0)
cv2.destroyAllWindows()
