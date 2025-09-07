import cv2

jerry=cv2.imread("jerry.png")

border=cv2.copyMakeBorder(jerry,10,10,10,10,cv2.BORDER_CONSTANT,value=1)

cv2.imshow("border Image",border)
cv2.waitKey(0)
cv2.destroyAllWindows()