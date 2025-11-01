import cv2

img = cv2.imread("simple.jpg")  
cv2.imshow("Image", img)
cv2.ellipse(img, (0, 350), (1200, 350), 0, 0, 180, 255, 2)

height, width = img.shape[:2]
print(height, width)

cv2.imshow("Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
          
                