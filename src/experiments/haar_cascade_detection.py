import cv2
import sys,os
class opencvs():

    def main(self):
        ints = 0
        cap = cv2.VideoCapture('2.mp4')

        #告诉OpenCV使用什么识别分类器
        classfier = cv2.CascadeClassifier("C:\\Users\\31169\\AppData\\Local\\Programs\\Python\\Python39\\Lib\\site-packages\\cv2\\data\\haarcascade_fullbody.xml")

        while cap.isOpened():

            #读取一帧数据
            ok, frame = cap.read()
            #显示方向
            frame = cv2.flip(frame,1)

            #将当前帧转换成灰度图像
            grey = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

            #检测结果
            faceRects = classfier.detectMultiScale(grey, scaleFactor = 1.1, minNeighbors = 4, minSize = (50, 150))

            #第一个参数是灰度图像
            #第三个参数是人脸检测次数，设置越高，误检率越低，但是对于迷糊图片，我们设置越高，越不易检测出来

            if len(faceRects) > 0:
                ints+=1
                for faceRect in faceRects:
                    x, y, w, h = faceRect
                    cv2.rectangle(frame, (x - 10, y - 10), (x + w + 10, y + h + 10), (0, 255, 0) , 1)
                    
                if ints >= 3:
                    ints = 0
                    #警报
                    os.system("sudo aplay 4611.wav")
            
              
              
            #显示图像
            cv2.imshow(' ', frame)           
            #键盘Q键结束
            c = cv2.waitKey(10)
            if c & 0xFF == ord('q'):
                break

        #释放摄像头并销毁所有窗口
        cap.release()
        cv2.destroyAllWindows()


if __name__ == '__main__':
    opencvs().main()


