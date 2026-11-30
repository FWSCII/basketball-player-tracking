from imutils.video import VideoStream, FPS
from PIL import Image  
import numpy as np
import argparse
import imutils
import time
import cv2
def on_EVENT_LBUTTONDOWN(event, x, y,flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        xy = "(%d,%d,%d)" % (img[y][x][0], img[y][x][1], img[y][x][2])
        a.append(x)
        b.append(y)
        print(a)
        print(b)

a =[]
b = []
video_name = '2.mp4'
vs = cv2.VideoCapture(video_name)
ret_val, frameL = vs.read()
frameL = imutils.resize(frameL, width=1920)
print(frameL.shape)
img=frameL
cv2.namedWindow("image")
cv2.setMouseCallback("image", on_EVENT_LBUTTONDOWN)
cv2.imshow("image", frameL)
cv2.waitKey(20000)
