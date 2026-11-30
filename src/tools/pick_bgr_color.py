import cv2
 
# 读取图片并缩放方便显示
img = cv2.imread('1.jpg')

 
def getposBgr(event, x, y, flags, param):
    if event==cv2.EVENT_LBUTTONDOWN:
        print("Bgr is", img[y, x])

cv2.imshow('Please click the main color on the jersey of the home team and the guest team, in order, please', img)
cv2.setMouseCallback("Please click the main color on the jersey of the home team and the guest team, in order, please", getposBgr)
cv2.waitKey(0)
