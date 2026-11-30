from imutils.video import VideoStream, FPS
from PIL import Image  
import numpy as np
import argparse
import imutils
import time
import cv2



def getM():
    pts1 = np.float32([[594,245], [336,326], [418,384],[1054,433]])
    pts2 = np.float32([[536,54],[325,234],[326,379],[537,557]]) 
    M=cv2.getPerspectiveTransform(pts1,pts2)
    return M

def cvt_pos(pos,cvt_mat_t,):
    u = pos[0]
    v = pos[1]
    x = (cvt_mat_t[0][0]*u+cvt_mat_t[0][1]*v+cvt_mat_t[0][2])/(cvt_mat_t[2][0]*u+cvt_mat_t[2][1]*v+cvt_mat_t[2][2])
    y = (cvt_mat_t[1][0]*u+cvt_mat_t[1][1]*v+cvt_mat_t[1][2])/(cvt_mat_t[2][0]*u+cvt_mat_t[2][1]*v+cvt_mat_t[2][2])
    return (x,y)

video_name = '2.mkv'
#Open standard halfcourt map
im=Image.open("halfcourt.jpg")
#resize into the same height with the video
im=im.resize((539,607))
#use the trained object detector
prototxt = 'MobileNetSSD_deploy.prototxt.txt'
model_path = 'MobileNetSSD_deploy.caffemodel'
#confidence level
confidence_ta = 0
CLASSES = ["background", "aeroplane", "bicycle", "bird","court","bottle", "bus", "car", "cat", "chair", "cow", "diningtable","dog", "horse", "motorbike", "person", "pottedplant", "sheep","sofa", "train", "tvmonitor"]
COLORS = np.random.uniform(0, 255, size=(len(CLASSES), 3))
net = cv2.dnn.readNetFromCaffe(prototxt, model_path)
vs = cv2.VideoCapture(video_name)
fps = 30
size=(1619,607)
fourcc=cv2.VideoWriter_fourcc(*'XVID')
videowrite=cv2.VideoWriter('output.avi',fourcc,fps,size)
time.sleep(2.0)
point_size=1
point_color=(0,0,255)
thickness=4
newM=getM()
while True:
#for i in range(1):
    ret_val, frameL = vs.read()
    if ret_val is False:
        break
    frameL = imutils.resize(frameL, width=1080)
    (h, w) = frameL.shape[:2]
    blob = cv2.dnn.blobFromImage(cv2.resize(frameL, (300, 300)), 0.007843, (300, 300), 127.5)
    net.setInput(blob)
    detections = net.forward()
    frameR=np.array(im)
    frameLsize=Image.fromarray(frameL)
    for i in np.arange(0, detections.shape[2]):
        confidence = detections[0, 0, i, 2]
        if confidence > confidence_ta:
            idx = int(detections[0, 0, i, 1])
            if(idx==15):
                box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
                (startX, startY, endX, endY) = box.astype("int")
                bottom_Pos=(int((startX+endX)/2),endY)
                new_Loc=cvt_pos(bottom_Pos,newM)
                
                
                
                label = "{}: {:.2f}%".format(CLASSES[idx],confidence * 100)
                cv2.rectangle(frameL, (startX, startY), (endX, endY),COLORS[idx], 2)
                y = startY - 15 if startY - 15 > 15 else startY + 15
                cv2.putText(frameL, label, (startX, y),cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLORS[idx], 2)
                cv2.circle(frameL, (int(bottom_Pos[0]),int(bottom_Pos[1])), point_size, point_color, thickness)
                cv2.circle(frameR, (int(new_Loc[0]),int(new_Loc[1])), point_size, point_color, thickness)
    frame=np.hstack((frameL,frameR))
    cv2.imshow("Frame", frame)
    videowrite.write(frame)
    key = cv2.waitKey(1) & 0xFF
videowrite.release()
cv2.destroyAllWindows()
vs.release()

