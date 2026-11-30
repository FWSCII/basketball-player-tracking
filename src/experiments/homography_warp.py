
import cv2
import numpy as np
 

    # Read source image.
im_src = cv2.imread('1.jpg')
pts_src = np.array([[1423,525], [784,716], [998,861],[2476,963]])
im_dst = cv2.imread('halfcourt.jpg')
pts_dst = np.array([[329,182],[213,284],[212,359],[332,456]])
HG,status= cv2.findHomography(pts_src, pts_dst)
print(type(im_dst))
im_out = cv2.warpPerspective(im_src, HG, (im_dst.shape[1],im_dst.shape[0]))
print(im_out)
cv2.imshow("Source Image", im_src)
cv2.imshow("Destination Image", im_dst)
cv2.imshow("",im_out)
cv2.waitKey(0)
cv2.destroyAllWindows()
