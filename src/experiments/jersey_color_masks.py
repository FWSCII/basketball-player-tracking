import cv2 as cv
import numpy as np
 
            
def checkPercentage(x1,y1,x2,y2,dst):
    cnt=0
    for i in range(x1,x2+1):
        for j in range(y1,y2+1):
            if(int(dst[i][j][0])==0 and int(dst[i][j][1])==0 and int(dst[i][j][2])==0):
                cnt+=1
    print((cnt/((y2-y1)*(x2-x1)))*100)
    
def extrace_object_demo2(LB,UB):
    lower_hsv = np.array(LB)
    upper_hsv = np.array(UB)
    mask = cv.inRange(hsv, lowerb=lower_hsv, upperb=upper_hsv)
    dst = cv.bitwise_and(src, src, mask=mask)
    cv.imshow('dst',dst)
    cv.waitKey(5000)
    #percentage=checkPercentage(startX,startY,endX,endY,dst)
    #return percentage


    
def toHSVLowerUpper(B,G,R):
    color = np.uint8([[[B,G,R]]])
    hsv_color = cv.cvtColor(color, cv.COLOR_BGR2HSV)
    hue = hsv_color[0][0][0]
    lowerBond=[hue-10,10,10]
    upperBond=[hue+10,255,255]
    return [lowerBond,upperBond]


def getposBgr(event, x, y, flags, param):
    global color
    global ClickCnt
    if event==cv.EVENT_LBUTTONDOWN and ClickCnt<=1:
        clickedBlue=src[y][x][0]
        clickedGreen=src[y][x][1]
        clickedRed=src[y][x][2]
        color[ClickCnt]=toHSVLowerUpper(clickedBlue,clickedGreen,clickedRed)
        ClickCnt+=1
        
global color
color=[[0]]*2
ClickCnt=0
src = cv.imread("1.jpg")
hsv = cv.cvtColor(src, cv.COLOR_BGR2HSV)
cv.imshow('Please click the main color on the jersey of the home team and the guest team, in order, please', src)
cv.setMouseCallback("Please click the main color on the jersey of the home team and the guest team, in order, please", getposBgr)
cv.waitKey(5000)


print(color[0])
print(color[1])

homePercentage=extrace_object_demo2(color[0][0],color[0][1])
guestPercentage=extrace_object_demo2(color[1][0],color[1][1])

cv.waitKey(5000)
cv.destroyAllWindows()



 



