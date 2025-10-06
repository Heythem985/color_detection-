import cv2
from util import get_limits
from PIL import Image


cam = cv2.VideoCapture(0)
yellow = [0,255,255]

while True :
    ret , fram = cam.read()
    img_hsv = cv2.cvtColor(fram,cv2.COLOR_BGR2HSV)
    lowerLimit, upperLimit = get_limits(color= yellow)
    mask = cv2.inRange(img_hsv,lowerLimit, upperLimit)
    mask_ = Image.fromarray(mask)
    bbox = mask_.getbbox()
    if bbox is not None : 
        x1,y1,x2,y2 = bbox 
        fram =cv2.rectangle(fram,(x1,y1),(x2,y2),(0,255,0),5)
    cv2.imshow('fram',fram)
    if cv2.waitKey(1) & 0xff == ord('q') : 
        break
cam.release()
cv2.destroyAllWindows()    