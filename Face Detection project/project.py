import cv2
trainedfacemodel = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
webcam = cv2.VideoCapture(0)
while True:
    workingcurrectly,video = webcam.read()
    blackandwhite = cv2.cvtColor(video,cv2.COLOR_BGR2GRAY)
    face=trainedfacemodel.detectMultiScale(blackandwhite)
    for (x,y,w,h) in face:
        cv2.rectangle(video,(x,y),(x+w,y+h),(0,0,255),3)
    cv2.imshow("My project",video)
    key = cv2.waitKey(1)
    if key == 32:
        break
webcam.release()
cv2.destroyAllWindows()