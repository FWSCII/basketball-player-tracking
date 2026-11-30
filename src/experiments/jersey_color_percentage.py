import cv2 as cv
import numpy as np
 
            
def checkPercentage(x1,y1,x2,y2,dst):
    cnt=0
    for i in range(x1,x2+1):
        for j in range(y1,y2+1):
            if(int(dst[i][j][0])==0 and int(dst[i][j][1])==0 and int(dst[i][j][2])==0):
                cnt+=1
    print((cnt/((y2-y1)*(x2-x1)))*100)
    
def extrace_object_demo2(LB,UB,startX,startY,endX,endY):
    lower_hsv = np.array(LB)
    upper_hsv = np.array(UB)
    mask = cv.inRange(hsv, lowerb=lower_hsv, upperb=upper_hsv)
    dst = cv.bitwise_and(src, src, mask=mask)
    checkPercentage(startX,startY,endX,endY,dst)
    cv.imshow("mask", dst)
    cv.waitKey(40)


    
def toHSVLowerUpper(B,G,R):
    color = np.uint8([[[B,G,R]]])
    hsv_color = cv.cvtColor(color, cv.COLOR_BGR2HSV)
    hue = hsv_color[0][0][0]
    lowerBond=[hue-10,10,10]
    upperBond=[hue+10,255,255]
    getBoundaries(lowerBond,upperBond)


def getposBgr(event, x, y, flags, param):
    global clickedBlue,clickedGreen,clickedRed
    if event==cv.EVENT_LBUTTONDOWN:
        clickedBlue=src[y][x][0]
        clickedGreen=src[y][x][1]
        clickedRed=src[y][x][2]
        toHSVLowerUpper(clickedBlue,clickedGreen,clickedRed)

blue,green,red=50,53,134

src = cv.imread("1.jpg")
hsv = cv.cvtColor(src, cv.COLOR_BGR2HSV)
cv.imshow('Please click the main color on the jersey of the home team and the guest team, in order, please', src)
cv.setMouseCallback("Please click the main color on the jersey of the home team and the guest team, in order, please", getposBgr)
cv.waitKey(0)






extrace_object_demo2(lowerBond,upperBond,422,1295,565,1366)
 
cv.waitKey(0)
cv.destroyAllWindows()
 



