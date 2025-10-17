import cv2 
import numpy as np

img = cv2.imread('/home/souro/Documents/iiest/MTECH PROJECT/clock1.jpg',0)

img = np.float32(img)
dst = cv2.cornerHarris(img,2,3,0.04)

dst = cv2.dilate(dst,None)

ret,dst = cv2.threshold(dst,0.0001*dst.max(),255,0)

cv2.namedWindow('dst',cv2.WINDOW_NORMAL)
cv2.imshow('dst',dst)
cv2.waitKey(0)
cv2.destroyAllWindows()
