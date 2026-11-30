import cv2
import numpy as np
from PIL import Image

color_list=['red','blue','white']
boundaries = [
    ([-10, 100, 100], [10, 255, 255]), #red
    ([97,100,100], [117,255,255]), #white
    ([80,100,100],[100,255,255]) #white
    ]
image=np.array(Image.open('1.jpg'))
hsv = cv2.cvtColor(image, cv2.COLOR_RGB2HSV)
mask = cv2.inRange(hsv, np.array(boundaries[0][0]), np.array(boundaries[0][1]))
output = cv2.bitwise_and(image, image, mask = mask)
