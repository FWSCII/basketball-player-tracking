import cv2
cap = cv2.VideoCapture('2.mp4')
if cap.isOpened():
    current_frame = 0
    while True:
        ret, frame = cap.read()
        if ret is False:
             break
        if ret:
            name = f'source_img/{current_frame}.jpg'
            #print(f"Creating file... {name}")
            cv2.imwrite(name, frame)
        current_frame += 1
    cap.release()
cv2.destroyAllWindows()
