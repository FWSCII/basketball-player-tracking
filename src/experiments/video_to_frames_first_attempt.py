#video to img
import cv2
vc=cv2.VideoCapture("2.mp4")
c=1
if vc.isOpened():
    rval,frame=vc.read()
else:
    rval=False
while rval:
    rval,frame=vc.read()
    if not rval:
        break
    cv2.imwrite('source_img/'+str(c)+'.jpg',frame)
    c=c+1
    cv2.waitKey(1)
vc.release()
