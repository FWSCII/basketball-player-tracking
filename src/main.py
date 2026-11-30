from imutils.video import VideoStream, FPS
from PIL import Image  
import numpy as np
import argparse
import imutils
import time
import cv2


def checkPercentage(x1,y1,x2,y2,dst):
    cnt=0
    for i in range(x1,x2+1):
        for j in range(y1,y2+1):
            if(int(dst[i][j][0])==0 and int(dst[i][j][1])==0 and int(dst[i][j][2])==0):
                cnt+=1
    pt=((cnt/((y2-y1)*(x2-x1)))*100)
    #print(pt)
    return pt
    
def extrace_object_demo2(LB,UB,startX,startY,endX,endY):
    lower_hsv = np.array(LB)
    upper_hsv = np.array(UB)
    mask = cv2.inRange(hsv, lowerb=lower_hsv, upperb=upper_hsv)
    dst = cv2.bitwise_and(src, src, mask=mask)
    #cv2.imshow("dst",dst)
    #key = cv2.waitKey(4000) 
    #cv2.imwrite("first dst",dst)
    percentage=checkPercentage(startX,startY,endX,endY,dst)
    return percentage


    
def toHSVLowerUpper(B,G,R):
    color = np.uint8([[[B,G,R]]])
    hsv_color = cv2.cvtColor(color, cv2.COLOR_BGR2HSV)
    hue = hsv_color[0][0][0]
    lowerBond=[hue-10,10,10]
    upperBond=[hue+10,255,255]
    return [lowerBond,upperBond]


def getposBgr(event, x, y, flags, param):
    global color
    global ClickCnt
    if event==cv2.EVENT_LBUTTONDOWN and ClickCnt<=1:
        clickedBlue=src[y][x][0]
        clickedGreen=src[y][x][1]
        clickedRed=src[y][x][2]
        color[ClickCnt]=toHSVLowerUpper(clickedBlue,clickedGreen,clickedRed)
        ClickCnt+=1
        
        
def getM():
    pts1 = np.float32([[527,343], [447,394], [572,426],[1065,421]])
    pts2 = np.float32([[536,54],[325,234],[326,379],[537,557]]) 
    M=cv2.getPerspectiveTransform(pts1,pts2)
    return M

def cvt_pos(pos,cvt_mat_t,):
    u = pos[0]
    v = pos[1]
    x = (cvt_mat_t[0][0]*u+cvt_mat_t[0][1]*v+cvt_mat_t[0][2])/(cvt_mat_t[2][0]*u+cvt_mat_t[2][1]*v+cvt_mat_t[2][2])
    y = (cvt_mat_t[1][0]*u+cvt_mat_t[1][1]*v+cvt_mat_t[1][2])/(cvt_mat_t[2][0]*u+cvt_mat_t[2][1]*v+cvt_mat_t[2][2])
    return (x,y)

def getFirstFrameFromVid(vidname):
    vs2 = cv2.VideoCapture(vidname)
    ret_valone, frameone = vs2.read()
    frameone = imutils.resize(frameone, width=1080)
    return frameone

def SmallBoxPos(startX,startY,endX,endY):
    return [int(startX+0.05*(endX-startX)),int(startY+0.05*(endY-startY)),int(startX+0.95*(endX-startX)),int(startY+0.5*(endY-startY))]

video_name = '2.mp4'
#Open standard halfcourt map
im=Image.open("halfcourt.jpg")
#resize into the same height with the video
im=im.resize((539,607))
#use the trained object detector

global color
color=[[0]]*3
ClickCnt=0

src=getFirstFrameFromVid(video_name)
hsv = cv2.cvtColor(src, cv2.COLOR_BGR2HSV)
cv2.imshow('Please click the main color on the jersey of the home team and the guest team, in order, please', src)
cv2.setMouseCallback("Please click the main color on the jersey of the home team and the guest team, in order, please", getposBgr)
cv2.waitKey(10000)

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
videowrite=cv2.VideoWriter('output2.avi',fourcc,fps,size)
time.sleep(2.0)
point_size=1
point_color=(0,0,255)
point_color_guest=(0,255,0)
point_color_home=(255,0,0)
point_color_ref=(0,0,0)
thickness=4
newM=getM()
frameR=np.array(im)
Offensedefense=input('type in Offense or Defense')
while True:
#for i in range(1):
    ret_val, frameL = vs.read()
    if ret_val is False:
        break
    frameL = imutils.resize(frameL, width=1080)
    src=frameL.copy()
    hsv = cv2.cvtColor(src, cv2.COLOR_BGR2HSV)
    (h, w) = frameL.shape[:2]
    blob = cv2.dnn.blobFromImage(cv2.resize(frameL, (300, 300)), 0.007843, (300, 300), 127.5)
    net.setInput(blob)
    detections = net.forward()
    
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
                SmallBoxLoc=SmallBoxPos(int(startX),int(startY),int(endX),int(endY))
                
                SmallStartX=SmallBoxLoc[0]
                SmallStartY=SmallBoxLoc[1]
                SmallEndX=SmallBoxLoc[2]
                SmallEndY=SmallBoxLoc[3]
                print(frameL.shape)
                homePercentage=extrace_object_demo2(color[0][0],color[0][1],SmallStartY,SmallStartX,SmallEndY,SmallEndX)
                guestPercentage=extrace_object_demo2(color[1][0],color[1][1],SmallStartY,SmallStartX,SmallEndY,SmallEndX)
                #refPercentage=extrace_object_demo2(color[2][0],color[2][1],SmallStartY,SmallStartX,SmallEndY,SmallEndX)
                #if(Offensedefense=='Offense' and int(homePercentage)==max(int(guestPercentage),int(guestPercentage),int(refPercentage))):
                if(homePercentage<=guestPercentage):
                    label="home"
                    cv2.circle(frameL, (int(bottom_Pos[0]),int(bottom_Pos[1])), point_size, point_color_home, thickness)
                    cv2.circle(frameR, (int(new_Loc[0]),int(new_Loc[1])), point_size, point_color_home, thickness)
                #elif(Offensedefense=='Defense' and int(guestPercentage)==max(int(guestPercentage),int(guestPercentage),int(refPercentage))):
                if(homePercentage>=guestPercentage):
                    label="guest"
                    cv2.circle(frameL, (int(bottom_Pos[0]),int(bottom_Pos[1])), point_size, point_color_guest, thickness)
                    cv2.circle(frameR, (int(new_Loc[0]),int(new_Loc[1])), point_size, point_color_guest, thickness)
                #else:
                #    label="ref"
                #    cv2.circle(frameL, (int(bottom_Pos[0]),int(bottom_Pos[1])), point_size, point_color_ref, thickness)
                #    cv2.circle(frameR, (int(new_Loc[0]),int(new_Loc[1])), point_size, point_color_ref, thickness)
                #cv2.rectangle(frameL, (startX, startY), (endX, endY),COLORS[idx], 2)
                #cv2.rectangle(frameL, (SmallStartX, SmallStartY), (SmallEndX, SmallEndY),(255,0,0), 2)
                
                y = startY - 15 if startY - 15 > 15 else startY + 15
                cv2.putText(frameL, label, (startX, y),cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLORS[idx], 2)
                
                
                #cv2.circle(frameL, (int(startX),int(startY)),point_size,(0,255,0),thickness)
                #cv2.putText(frameL,"startX,startY",(int(startX),int(startY)),cv2.FONT_HERSHEY_SIMPLEX, 0.5, point_color, 2)
                
                #cv2.circle(frameL, (int(endX),int(endY)),point_size,(0,255,0),thickness)
                #cv2.putText(frameL,"endX,endY",(int(endX),int(endY)),cv2.FONT_HERSHEY_SIMPLEX, 0.5, point_color, 2)
                
                
                
    frame=np.hstack((frameL,frameR))
    cv2.imshow("Frame", frame)
    videowrite.write(frame)
    key = cv2.waitKey(1) & 0xFF
videowrite.release()
cv2.destroyAllWindows()
vs.release()

