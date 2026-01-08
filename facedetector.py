import cv2 as cv #Importing the OpenCV library


face_detector = cv.CascadeClassifier('haar_face.xml') #Replace with the name of the frontal face cascade if different.
live_feed = cv.VideoCapture(0)
isTrue, frame = live_feed.read()
(height, width) = frame.shape[:2] 
 
#Creating the GUI and trackbars.
def nothing(x):
    pass

cv.namedWindow('Face Detector with Minsize and Maxsize trackbars')

cv.createTrackbar('Neighbours', 'Face Detector with Minsize and Maxsize trackbars', 2, 15, nothing)

cv.createTrackbar('Minsize Width', 'Face Detector with Minsize and Maxsize trackbars', 120, width, nothing)
cv.createTrackbar('Minsize Height', 'Face Detector with Minsize and Maxsize trackbars', 140, height, nothing)
cv.createTrackbar('Maxsize Width', 'Face Detector with Minsize and Maxsize trackbars', 200, width, nothing)
cv.createTrackbar('Maxsize Height', 'Face Detector with Minsize and Maxsize trackbars', 200, height, nothing)


#Reading and displaying the video, responding to changes in the trackbars, displaying a green rectangle over the detected face.
while True:
    minw = cv.getTrackbarPos('Minsize Width', 'Face Detector with Minsize and Maxsize trackbars')
    minh = cv.getTrackbarPos('Minsize Height', 'Face Detector with Minsize and Maxsize trackbars')
    maxw = cv.getTrackbarPos('Maxsize Width', 'Face Detector with Minsize and Maxsize trackbars')
    maxh = cv.getTrackbarPos('Maxsize Height', 'Face Detector with Minsize and Maxsize trackbars')
    neighbours = cv.getTrackbarPos('Neighbours', 'Face Detector with Minsize and Maxsize trackbars')



    isTrue, frame = live_feed.read()
    
    if not isTrue: #Error handling in case the webcam cannot be used
        print("Frame cannot be read")
        break
    else:
        gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY) #Convert to grayscale to reduce memory needed to process
        face = face_detector.detectMultiScale(gray, 1.0075, neighbours, minSize=(minw, minh), maxSize=(maxw, maxh))
        for (x, y, w, h) in face:
            cv.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv.imshow('Live Feed', frame)
        if cv.waitKey(20) & 0XFF == ord('q'):
            break


live_feed.release()
cv.destroyAllWindows()

