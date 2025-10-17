import numpy as np
import cv2
img = cv2.imread('/home/souro/Documents/iiest/MTECH PROJECT/IMG_20181210_114659.jpg',1)
print(img.shape)
rows,cols,val = img.shape
M = np.float32([[1,0,1000],[0,1,500]])
res = cv2.warpAffine(img,M,(cols,rows))
#res=cv2.resize(img,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
print(res.shape)
cv2.namedWindow('image',cv2.WINDOW_NORMAL)
cv2.imshow('image',res)
cv2.waitKey(0)
cv2.destroyAllWindows()
