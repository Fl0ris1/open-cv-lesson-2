import cv2

tom=cv2.imread("tom.png")
cv2.imshow("original image",tom)
cv2.waitKey(0)

tom1=cv2.resize(tom,(500,300))
cv2.imshow("streched image",tom1)
cv2.waitKey(0)

cv2.destroyAllWindows()