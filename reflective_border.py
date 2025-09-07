import cv2

jerry=cv2.imread("jerry.png")

border=cv2.copyMakeBorder(jerry,50,10,20,40,cv2.BORDER_REFLECT,value=1)

cv2.imshow("reflect border",border)
cv2.waitKey(0)
cv2.destroyAllWindows()