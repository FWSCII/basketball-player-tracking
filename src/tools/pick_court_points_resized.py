from imutils.video import VideoStream, FPS
from PIL import Image  
import numpy as np
import argparse
import imutils
import time
import cv2
import cv2

#图片路径
img = Image.open('halfcourt.jpg')
img=img.resize((959,1080))
img=np.array(img)
print(type(img))
#img=cv2.resize(img,(300,300))
tmp=img.shape
print(tmp[0])
print(tmp[1])
a =[]
b = []
def on_EVENT_LBUTTONDOWN(event, x, y,flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        xy = "(%d,%d,%d)" % (img[y][x][0], img[y][x][1], img[y][x][2])
        a.append(x)
        b.append(y)
        cv2.circle(img, (x, y), 1, (0, 0, 255), thickness=-1)
        cv2.putText(img, xy, (x, y), cv2.FONT_HERSHEY_PLAIN,
                    1.0, (0, 0, 0), thickness=1)
        cv2.imshow("image", img)
        print(a)
        print(b)
        
cv2.namedWindow("image")

cv2.setMouseCallback("image", on_EVENT_LBUTTONDOWN)
cv2.imshow("image", img)
cv2.waitKey(20000)

