import numpy as np
import cv2
img = cv2.imread('/home/souro/Documents/iiest/MTECH PROJECT/IMG_20181210_114659.jpg',1)
cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
cv2.namedWindow('image',cv2.WINDOW_NORMAL)
cv2.imshow('image',img)
cv2.waitKey(0)
cv2.destroyAllWindows()

