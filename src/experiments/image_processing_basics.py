import cv2
from matplotlib import pyplot as plt
img = cv2.imread('example.jpeg')
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
plt.show()

#sample code from https://zhuanlan.zhihu.com/p/159549597
img = cv2.imread('example.jpeg')
height, width = img.shape[:2]
print(f'origin image shape:{img.shape}')
start_row = int(height * 0.15)
start_col = int(width * 0.15)
end_row = int(height * 0.85)
end_col = int(width * 0.85)
cropped_image = img[start_row:end_row, start_col:end_col]
print(f'crop image shape:{cropped_image.shape}')
plt.axis('off')
plt.imshow(cv2.cvtColor(cropped_image, cv2.COLOR_BGR2RGB))
plt.show()

#sample code from https://blog.csdn.net/a13602955218/article/details/84260237
import numpy as np
img = cv2.imread('example.jpeg')
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
lower_red = np.array([20, 20, 20])
upper_red = np.array([200, 200, 200])
# mask -> 1 channel
mask = cv2.inRange(hsv, lower_red, upper_red)
#lower20===>0,upper200==>0
cv2.imshow('hsv',mask)
cv2.waitKey(10000)
