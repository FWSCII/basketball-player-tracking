from imutils.video import VideoStream, FPS
from PIL import Image  
import numpy as np
import argparse
import imutils
import time
import cv2
def getFirstFrameFromVid(vidname):
    vs2 = cv2.VideoCapture(vidname)
    ret_valone, frameone = vs2.read()
    frameone = imutils.resize(frameone, width=1080)
    return frameone

tmpimg=getFirstFrameFromVid('2.mp4')
print(type(tmpimg))
cv2.imwrite('frameone.jpg',tmpimg)
