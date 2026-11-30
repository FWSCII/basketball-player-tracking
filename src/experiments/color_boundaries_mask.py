import cv2
from PIL import Image

color_list=['red','blue','white']
boundaries = [
    ([-10, 100, 100], [10, 255, 255]), #red
    ([97,100,100], [117,255,255]), #white
    ([80,100,100],[100,255,255]) #white
    ]
image=Image.open('1.jpg')
mask = cv2.inRange(image, boundaries[0][0], boundaries[0][1])
output = cv2.bitwise_and(image, image, mask = mask)
