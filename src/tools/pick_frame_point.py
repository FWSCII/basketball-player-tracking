import cv2 as cv

import cv2 
import numpy as np

# 1.获取图像
cap = cv.VideoCapture('./1.mp4')

# 2.获取第一帧图像，并指定目标位置
ret, frame = cap.read()
a=[]
b=[]
def on_EVENT_LBUTTONDOWN(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        xy = "%d,%d" % (x, y)
        a.append(x)
        b.append(y)
        cv2.circle(frame, (x, y), 1, (0, 0, 255), thickness=-1)
        cv2.putText(frame, xy, (x, y), cv2.FONT_HERSHEY_PLAIN,
                    1.0, (0, 0, 0), thickness=1)
        cv2.imshow("image", frame)
        print(x,y)
 
 
cv2.namedWindow("image")
cv2.setMouseCallback("image", on_EVENT_LBUTTONDOWN)
cv2.imshow("image", frame)
cv2.waitKey(0)
print(a[0], b[0])
