import cv2
cap = cv2.VideoCapture('/home/souro/Documents/iiest/MTECH PROJECT/penalty.mp4')
cap.set(cv2.CAP_PROP_POS_MSEC,72850)
cap.set(5,1)
print(cap.get(5))
success,frame = cap.read()
count = 0
while count<=44:
    success,frame = cap.read()
    cv2.imwrite("./frame1/frame%d.jpg" % count,frame)
    if cv2.waitKey(10) == 27:
        break
    count += 1


