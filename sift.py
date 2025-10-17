import cv2
import numpy as np

img = cv2.imread('/home/souro/Documents/iiest/MTECH PROJECT/clock1.jpg',0)

sift = cv2.xfeatures2d.SIFT_create()
kps,descs = sift.detectAndCompute(img,None)

img1 = cv2.drawKeypoints(img,kps,outImage=np.array([]),color=(0,0,255))

cv2.namedWindow('sift',cv2.WINDOW_NORMAL)
cv2.imshow('sift',img1)
cv2.waitKey(0)
cv2.destroyAllWindows()

