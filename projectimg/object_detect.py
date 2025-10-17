import numpy as np
import cv2
import math
img = cv2.imread('/home/souro/Documents/iiest/MTECH PROJECT/imgprocessing in opencv/frame1/frame41.jpg',0)
template = cv2.imread('/home/souro/Documents/iiest/MTECH PROJECT/imgprocessing in opencv/frame1/ball9.jpg',0)
w,h = template.shape[::-1]
template2 = cv2.imread('/home/souro/Documents/iiest/MTECH PROJECT/imgprocessing in opencv/frame1/goalline1.jpg',0)
w1,h1 = template2.shape[::-1]
template3 = cv2.imread('/home/souro/Documents/iiest/MTECH PROJECT/imgprocessing in opencv/frame1/goalline2.jpg',0)
w2,h2 = template3.shape[::-1]
methods = ['cv2.TM_CCOEFF','cv2.TM_CCOEFF_NORMED','cv2.TM_CCORR','cv2.TM_CCORR_NORMED','cv2.TM_SQDIFF','cv2.TM_SQDIFF_NORMED']

result1 = cv2.matchTemplate(img,template2,cv2.TM_SQDIFF_NORMED)
min_val,max_val,min_loc,max_loc = cv2.minMaxLoc(result1)
left = min_loc
ref1 = (left[0],left[1] + h1)
#print(ref1)
result2 = cv2.matchTemplate(img,template2,cv2.TM_SQDIFF_NORMED)
min_val,max_val,min_loc,max_loc = cv2.minMaxLoc(result2)
right = min_loc
ref2 = (right[0] + w2,right[1] + h2)
#print(ref2)
x_ref = ref2[0]-ref1[0]
y_ref = ref2[1]-ref1[1]
g_l = math.sqrt(x_ref*x_ref + y_ref*y_ref) 
g_s = y_ref/x_ref
#print(x_ref,y_ref)
#print(g_s)
angle1 = math.degrees(math.atan(g_s))
#print(angle1)
inter_x = (ref1[0] + math.sqrt(0.798)*ref2[0])/(1+math.sqrt(0.798))
inter_y = g_s * (inter_x - ref1[0]) + ref1[1]
#print(inter_x,inter_y)
p_s = (462 - inter_y)/(1058 - inter_x)
#print(p_s)
angle2 = math.degrees(math.atan(p_s))
#print(angle2)

res = cv2.matchTemplate(img,template,cv2.TM_SQDIFF_NORMED)
min_val,max_val,min_loc,max_loc = cv2.minMaxLoc(res)
top_left = min_loc
bottom_right = (top_left[0] + w, top_left[1] + h)
cv2.rectangle(img,top_left,bottom_right,255,2)
cv2.namedWindow('image1',cv2.WINDOW_NORMAL)
cv2.imshow('image1',img)
img_x = (top_left[0] + bottom_right[0])/2
img_y = (top_left[1] + bottom_right[1])/2

x_point = img_x
y_point = abs(p_s*(img_x - inter_x) + inter_y)
z_point = y_point - img_y


distance = math.sqrt(x_point*x_point + y_point*y_point + z_point*z_point)


f = open("./frame1/ballposition.txt","a+")
f.write("(%d,%d)\t"% (img_x,img_y))
f.write("(%d,%d,%d)\t"% (x_point,y_point,z_point))
f.write("%d\n"% distance)
f.close()

cv2.waitKey(0)    
cv2.destroyAllWindows()


