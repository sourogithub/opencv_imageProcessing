import numpy as np
import cv2
img = cv2.imread('/home/souro/Documents/iiest/MTECH PROJECT/IMG_20181210_114659.jpg',1)
 
rows,cols,ch = img.shape
cv2.circle(img,(160,200),50,(0,0,255),-1)
cv2.circle(img,(3200,200),50,(0,0,255),-1)
cv2.circle(img,(160,2500),50,(0,0,255),-1)

pts1 = np.float32([[160,200],[3200,200],[160,2500]])
pts2 = np.float32([[0,0],[3200,200],[700,2500]])

M = cv2.getAffineTransform(pts1,pts2)
result = cv2.warpAffine(img,M,(cols,rows))

cv2.namedWindow('image',cv2.WINDOW_NORMAL)
cv2.namedWindow('result',cv2.WINDOW_NORMAL)
cv2.imshow('image',img)
cv2.imshow('result',result)
cv2.waitKey(0)
cv2.destroyAllWindows()

