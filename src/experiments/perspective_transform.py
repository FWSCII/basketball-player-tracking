##perspective transform code
import cv2 
import numpy as np
from matplotlib import pyplot as plt
 
img=cv2.imread('1.jpg') 
rows,cols,ch = img.shape 
pts1 = np.float32([[1423,525], [784,716], [998,861],[2476,963]])
pts2 = np.float32([[290,29],[175,128],[176,204],[290,302]]) 
 
M=cv2.getPerspectiveTransform(pts1,pts2)
dst=cv2.warpPerspective(img,M,(291,328))  

def cvt_pos(pos,cvt_mat_t):
    u = pos[0]
    v = pos[1]
    x = (cvt_mat_t[0][0]*u+cvt_mat_t[0][1]*v+cvt_mat_t[0][2])/(cvt_mat_t[2][0]*u+cvt_mat_t[2][1]*v+cvt_mat_t[2][2])
    y = (cvt_mat_t[1][0]*u+cvt_mat_t[1][1]*v+cvt_mat_t[1][2])/(cvt_mat_t[2][0]*u+cvt_mat_t[2][1]*v+cvt_mat_t[2][2])
    return (x,y)

pos=(1000,800)
plt.imshow(img)
plt.plot(pos[0],pos[1],'o')
plt.show()
new_pos=cvt_pos(pos,M)
plt.close()
plt.imshow(dst)
print(new_pos)
plt.plot(new_pos[0],new_pos[1],'o')
plt.show()
cv2.waitKey(0)
cv2.destroyAllWindows()
