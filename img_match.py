import cv2
import numpy as np

img1 = cv2.imread('/home/souro/Documents/iiest/MTECH PROJECT/clock3.jpg',0)
img2 = cv2.imread('/home/souro/Documents/iiest/MTECH PROJECT/clock4.jpg',0)

#sift = cv2.xfeatures2d.SIFT_create()
orb = cv2.ORB_create()

kp1, des1 = orb.detectAndCompute(img1,None)
kp2, des2 = orb.detectAndCompute(img2,None)

bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)

matches = bf.match(des1,des2)

matches = sorted(matches, key = lambda x:x.distance)

img3 = cv2.drawMatches(img1,kp1,img2,kp2,matches[:50],outImg=np.array([]),flags=2)

cv2.namedWindow('match',cv2.WINDOW_NORMAL)
cv2.imshow('match',img3)
cv2.waitKey(0)
cv2.destroyAllWindows()


