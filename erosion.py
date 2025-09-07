import cv2
import numpy as np

tom=cv2.imread("tom.png",1)

kernel=np.ones((5,5),np.uint8)

eroded_img=cv2.erode(tom,kernel)

cv2.imshow("eroded img",eroded_img)

cv2.waitKey(0)
cv2.destroyAllWindows()
