import numpy as np
import cv2
import math
img = cv2.imread('/home/souro/Documents/iiest/MTECH PROJECT/imgprocessing in opencv/frame1/frame22.jpg',0)
template = cv2.imread('/home/souro/Documents/iiest/MTECH PROJECT/imgprocessing in opencv/frame1/ball5.jpg',0)
img2 = img.copy()
w,h = template.shape[::-1]
template2 = cv2.imread('/home/souro/Documents/iiest/MTECH PROJECT/imgprocessing in opencv/frame1/goalline.jpg',0)
wi,he = template2.shape[::-1]
methods = ['cv2.TM_CCOEFF','cv2.TM_CCOEFF_NORMED','cv2.TM_CCORR','cv2.TM_CCORR_NORMED','cv2.TM_SQDIFF','cv2.TM_SQDIFF_NORMED']
result = cv2.matchTemplate(img2,template2,cv2.TM_SQDIFF_NORMED)
min_val,max_val,min_loc,max_loc = cv2.minMaxLoc(result)
left = min_loc
ref = (left[0],left[1] - he)
img = img2.copy()
res = cv2.matchTemplate(img,template,cv2.TM_SQDIFF_NORMED)
min_val,max_val,min_loc,max_loc = cv2.minMaxLoc(res)
top_left = min_loc
bottom_right = (top_left[0] + w, top_left[1] + h)
cv2.rectangle(img,top_left,bottom_right,255,2)
cv2.namedWindow('image1',cv2.WINDOW_NORMAL)
cv2.imshow('image1',img)
x = (top_left[0] + bottom_right[0])/2
y = (top_left[1] + bottom_right[1])/2
x_dist = ref[0] - x
y_dist = ref[1] - y
distance = math.sqrt(x_dist*x_dist + y_dist*y_dist)
if x_dist < 0:
    distance = distance
else:
    distance = -distance
f = open("./frame1/ballposition.txt","a+")
f.write("(%d,%d)\t"% (x,y))
f.write("(%d,%d)\t"% (ref[0],ref[1]))
f.write("%d\n"% distance)
f.close()

cv2.waitKey(0)    
cv2.destroyAllWindows()


