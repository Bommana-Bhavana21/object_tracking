# # # # # # from tkinter import messagebox
# # # # # # from tkinter import *
# # # # # # from tkinter import simpledialog
# # # # # # import tkinter
# # # # # # from tkinter import filedialog
# # # # # # from tkinter.filedialog import askopenfilename
# # # # # # import imutils
# # # # # # import time
# # # # # # import cv2
# # # # # # import numpy as np

# # # # # # main = tkinter.Tk()
# # # # # # main.title("Object Tracking Using Python")
# # # # # # main.geometry("1300x1200")

# # # # # # net = cv2.dnn.readNetFromCaffe("MobileNetSSD_deploy.prototxt.txt","MobileNetSSD_deploy.caffemodel")
    

# # # # # # global filename
# # # # # # global train
# # # # # # global ga_acc, bat_acc, bee_acc
# # # # # # global classifier

# # # # # # CLASSES = ["background", "aeroplane", "bicycle", "bird", "boat",
# # # # # # 	"bottle", "bus", "car", "cat", "chair", "cow", "diningtable",
# # # # # # 	"dog", "horse", "motorbike", "person", "pottedplant", "sheep",
# # # # # # 	"sofa", "train", "tvmonitor"]
# # # # # # COLORS = np.random.uniform(0, 255, size=(len(CLASSES), 3))


# # # # # # def uploadVideo():
# # # # # #     global filename
# # # # # #     filename = filedialog.askopenfilename(initialdir="videos")
# # # # # #     pathlabel.config(text=filename)
# # # # # #     text.delete('1.0', END)
# # # # # #     text.insert(END,filename+" loaded\n");
# # # # # #     vc = cv2.VideoCapture(filename)
# # # # # #     while True:
# # # # # #         frame = vc.read()
# # # # # #         frame = frame if filename is None else frame[1] 
# # # # # #         if frame is None:
# # # # # #             break
# # # # # #         frame = imutils.resize(frame, width=500)
# # # # # #         (h, w) = frame.shape[:2]
# # # # # #         blob = cv2.dnn.blobFromImage(cv2.resize(frame, (300, 300)),0.007843, (300, 300), 127.5)
# # # # # #         net.setInput(blob)
# # # # # #         detections = net.forward()
# # # # # #         for i in np.arange(0, detections.shape[2]):
# # # # # #             confidence = detections[0, 0, i, 2]
# # # # # #             if confidence > 0.2:
# # # # # #                 idx = int(detections[0, 0, i, 1])
# # # # # #                 box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
# # # # # #                 (startX, startY, endX, endY) = box.astype("int")
# # # # # #                 if (confidence * 100) > 50:
# # # # # #                     label = "{}: {:.2f}%".format(CLASSES[idx],confidence * 100)
# # # # # #                     cv2.rectangle(frame, (startX, startY), (endX, endY),COLORS[idx], 2)
# # # # # #                     y = startY - 15 if startY - 15 > 15 else startY + 15
# # # # # #                     cv2.putText(frame, "Object detected in video", (startX, y),cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLORS[idx], 2)
# # # # # #                     text.insert(END,"Object detected in video"+"\n")
                    
# # # # # #         cv2.imshow("Frame", frame)
# # # # # #         key = cv2.waitKey(1) & 0xFF
# # # # # #         if key == ord("q"):
# # # # # #              break
        
# # # # # #     vc.stop() if filename is None else vc.release()
# # # # # #     cv2.destroyAllWindows()
                        


# # # # # # def webcamVideo():
# # # # # #     text.delete('1.0', END)
# # # # # #     webcamera = cv2.VideoCapture(0)
# # # # # #     time.sleep(0.25)
# # # # # #     oldFrame = None
# # # # # #     while True:
# # # # # #         (grab, frame) = webcamera.read()
# # # # # #         if not grab:
# # # # # #             break
# # # # # #         frame = imutils.resize(frame, width=500)
# # # # # #         gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
# # # # # #         gray = cv2.GaussianBlur(gray, (21, 21), 0)

# # # # # #         if oldFrame is None:
# # # # # #             oldFrame = gray
# # # # # #             continue
# # # # # #         (h, w) = frame.shape[:2]
# # # # # #         blob = cv2.dnn.blobFromImage(cv2.resize(frame, (300, 300)),0.007843, (300, 300), 127.5)
# # # # # #         net.setInput(blob)
# # # # # #         detections = net.forward()
# # # # # #         for i in np.arange(0, detections.shape[2]):
# # # # # #             confidence = detections[0, 0, i, 2]
# # # # # #             if confidence > 0.2:
# # # # # #                 idx = int(detections[0, 0, i, 1])
# # # # # #                 box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
# # # # # #                 (startX, startY, endX, endY) = box.astype("int")
# # # # # #                 if (confidence * 100) > 50:
# # # # # #                     label = "{}: {:.2f}%".format(CLASSES[idx],confidence * 100)
# # # # # #                     cv2.rectangle(frame, (startX, startY), (endX, endY),COLORS[idx], 2)
# # # # # #                     y = startY - 15 if startY - 15 > 15 else startY + 15
# # # # # #                     cv2.putText(frame, "Object detected in video", (startX, y),cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLORS[idx], 2)
# # # # # #                     text.insert(END,"Object detected in video"+"\n")
                    
# # # # # #         cv2.imshow("Frame", frame)
# # # # # #         key = cv2.waitKey(1) & 0xFF
# # # # # #         if key == ord("q"):
# # # # # #              break
        
# # # # # #     #webcamera.stop()
# # # # # #     webcamera.release()
# # # # # #     cv2.destroyAllWindows()
    
	


# # # # # # def exit():
# # # # # #     main.destroy()

    
# # # # # # font = ('times', 16, 'bold')
# # # # # # title = Label(main, text='Object Tracking Using Python')
# # # # # # title.config(bg='light cyan', fg='pale violet red')  
# # # # # # title.config(font=font)           
# # # # # # title.config(height=3, width=120)       
# # # # # # title.place(x=0,y=5)

# # # # # # font1 = ('times', 14, 'bold')
# # # # # # uploadButton = Button(main, text="Browse System Videos", command=uploadVideo)
# # # # # # uploadButton.place(x=50,y=100)
# # # # # # uploadButton.config(font=font1)  

# # # # # # pathlabel = Label(main)
# # # # # # pathlabel.config(bg='light cyan', fg='pale violet red')  
# # # # # # pathlabel.config(font=font1)           
# # # # # # pathlabel.place(x=460,y=100)

# # # # # # webcamButton = Button(main, text="Start Webcam Video Tracking", command=webcamVideo)
# # # # # # webcamButton.place(x=50,y=150)
# # # # # # webcamButton.config(font=font1) 

# # # # # # exitButton = Button(main, text="Exit", command=exit)
# # # # # # exitButton.place(x=330,y=150)
# # # # # # exitButton.config(font=font1) 


# # # # # # font1 = ('times', 12, 'bold')
# # # # # # text=Text(main,height=20,width=150)
# # # # # # scroll=Scrollbar(text)
# # # # # # text.configure(yscrollcommand=scroll.set)
# # # # # # text.place(x=10,y=250)
# # # # # # text.config(font=font1)


# # # # # # main.config(bg='snow3')
# # # # # # main.mainloop()




# # # # # from tkinter import messagebox
# # # # # from tkinter import *
# # # # # from tkinter import simpledialog
# # # # # import tkinter
# # # # # from tkinter import filedialog
# # # # # from tkinter.filedialog import askopenfilename
# # # # # import imutils
# # # # # import time
# # # # # import cv2
# # # # # import numpy as np

# # # # # main = tkinter.Tk()
# # # # # main.title("Object Tracking Using Python")
# # # # # main.geometry("1300x1200")

# # # # # net = cv2.dnn.readNetFromCaffe("MobileNetSSD_deploy.prototxt.txt","MobileNetSSD_deploy.caffemodel")
    

# # # # # global filename
# # # # # global train
# # # # # global ga_acc, bat_acc, bee_acc
# # # # # global classifier

# # # # # CLASSES = ["background", "aeroplane", "bicycle", "bird", "boat",
# # # # # 	"bottle", "bus", "car", "cat", "chair", "cow", "diningtable",
# # # # # 	"dog", "horse", "motorbike", "person", "pottedplant", "sheep",
# # # # # 	"sofa", "train", "tvmonitor"]
# # # # # COLORS = np.random.uniform(0, 255, size=(len(CLASSES), 3))


# # # # # def uploadVideo():
# # # # #     global filename
# # # # #     filename = filedialog.askopenfilename(initialdir="videos")
# # # # #     pathlabel.config(text=filename)
# # # # #     text.delete('1.0', END)
# # # # #     text.insert(END,filename+" loaded\n");
# # # # #     vc = cv2.VideoCapture(filename)
# # # # #     while True:
# # # # #         frame = vc.read()
# # # # #         frame = frame if filename is None else frame[1] 
# # # # #         if frame is None:
# # # # #             break
# # # # #         frame = imutils.resize(frame, width=500)
# # # # #         (h, w) = frame.shape[:2]
# # # # #         blob = cv2.dnn.blobFromImage(cv2.resize(frame, (300, 300)),0.007843, (300, 300), 127.5)
# # # # #         net.setInput(blob)
# # # # #         detections = net.forward()
# # # # #         for i in np.arange(0, detections.shape[2]):
# # # # #             confidence = detections[0, 0, i, 2]
# # # # #             if confidence > 0.2:
# # # # #                 idx = int(detections[0, 0, i, 1])
# # # # #                 box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
# # # # #                 (startX, startY, endX, endY) = box.astype("int")
# # # # #                 if (confidence * 100) > 50:
# # # # #                     label = "{}: {:.2f}%".format(CLASSES[idx],confidence * 100)
# # # # #                     cv2.rectangle(frame, (startX, startY), (endX, endY),COLORS[idx], 2)
# # # # #                     y = startY - 15 if startY - 15 > 15 else startY + 15
# # # # #                     cv2.putText(frame, "Object detected in video", (startX, y),cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLORS[idx], 2)
# # # # #                     text.insert(END,"Object detected in video"+"\n")
                    
# # # # #         cv2.imshow("Frame", frame)
# # # # #         key = cv2.waitKey(1) & 0xFF
# # # # #         if key == ord("q"):
# # # # #              break
        
# # # # #     vc.stop() if filename is None else vc.release()
# # # # #     cv2.destroyAllWindows()
                        


# # # # # def webcamVideo():
# # # # #     text.delete('1.0', END)
# # # # #     webcamera = cv2.VideoCapture(0)
# # # # #     time.sleep(0.25)
# # # # #     oldFrame = None
# # # # #     while True:
# # # # #         (grab, frame) = webcamera.read()
# # # # #         if not grab:
# # # # #             break
# # # # #         frame = imutils.resize(frame, width=500)
# # # # #         gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
# # # # #         gray = cv2.GaussianBlur(gray, (21, 21), 0)

# # # # #         if oldFrame is None:
# # # # #             oldFrame = gray
# # # # #             continue
# # # # #         (h, w) = frame.shape[:2]
# # # # #         blob = cv2.dnn.blobFromImage(cv2.resize(frame, (300, 300)),0.007843, (300, 300), 127.5)
# # # # #         net.setInput(blob)
# # # # #         detections = net.forward()
# # # # #         for i in np.arange(0, detections.shape[2]):
# # # # #             confidence = detections[0, 0, i, 2]
# # # # #             if confidence > 0.2:
# # # # #                 idx = int(detections[0, 0, i, 1])
# # # # #                 box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
# # # # #                 (startX, startY, endX, endY) = box.astype("int")
# # # # #                 if (confidence * 100) > 50:
# # # # #                     label = "{}: {:.2f}%".format(CLASSES[idx],confidence * 100)
# # # # #                     cv2.rectangle(frame, (startX, startY), (endX, endY),COLORS[idx], 2)
# # # # #                     y = startY - 15 if startY - 15 > 15 else startY + 15
# # # # #                     cv2.putText(frame, "Object detected in video", (startX, y),cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLORS[idx], 2)
# # # # #                     text.insert(END,"Object detected in video"+"\n")
                    
# # # # #         cv2.imshow("Frame", frame)
# # # # #         key = cv2.waitKey(1) & 0xFF
# # # # #         if key == ord("q"):
# # # # #              break
        
# # # # #     webcamera.release()
# # # # #     cv2.destroyAllWindows()
    

# # # # # # ---------- FIXED EXIT BEHAVIOR ----------
# # # # # def closeApp():
# # # # #     main.destroy()

# # # # # # Handle clicking the window's X button
# # # # # main.protocol("WM_DELETE_WINDOW", closeApp)
# # # # # # -----------------------------------------


# # # # # font = ('times', 16, 'bold')
# # # # # title = Label(main, text='Object Tracking Using Python')
# # # # # title.config(bg='light cyan', fg='pale violet red')  
# # # # # title.config(font=font)           
# # # # # title.config(height=3, width=120)       
# # # # # title.place(x=0,y=5)

# # # # # font1 = ('times', 14, 'bold')
# # # # # uploadButton = Button(main, text="Browse System Videos", command=uploadVideo)
# # # # # uploadButton.place(x=50,y=100)
# # # # # uploadButton.config(font=font1)  

# # # # # pathlabel = Label(main)
# # # # # pathlabel.config(bg='light cyan', fg='pale violet red')  
# # # # # pathlabel.config(font=font1)           
# # # # # pathlabel.place(x=460,y=100)

# # # # # webcamButton = Button(main, text="Start Webcam Video Tracking", command=webcamVideo)
# # # # # webcamButton.place(x=50,y=150)
# # # # # webcamButton.config(font=font1) 

# # # # # exitButton = Button(main, text="Exit", command=closeApp)
# # # # # exitButton.place(x=330,y=150)
# # # # # exitButton.config(font=font1) 

# # # # # font1 = ('times', 12, 'bold')
# # # # # text=Text(main,height=20,width=150)
# # # # # scroll=Scrollbar(text)
# # # # # text.configure(yscrollcommand=scroll.set)
# # # # # text.place(x=10,y=250)
# # # # # text.config(font=font1)

# # # # # main.config(bg='snow3')
# # # # # main.mainloop()














# # # from tkinter import messagebox
# # # from tkinter import *
# # # from tkinter import simpledialog
# # # import tkinter
# # # from tkinter import filedialog
# # # from tkinter.filedialog import askopenfilename
# # # import imutils
# # # import time
# # # import cv2
# # # import numpy as np

# # # main = tkinter.Tk()
# # # main.title("Object Tracking Using Python")
# # # main.geometry("1300x1200")

# # # # Load MobileNet SSD model
# # # net = cv2.dnn.readNetFromCaffe("MobileNetSSD_deploy.prototxt.txt","MobileNetSSD_deploy.caffemodel")

# # # global filename
# # # global train
# # # global ga_acc, bat_acc, bee_acc
# # # global classifier

# # # # Object classes
# # # CLASSES = ["background", "aeroplane", "bicycle", "bird", "boat",
# # # 	"bottle", "bus", "car", "cat", "chair", "cow", "diningtable",
# # # 	"dog", "horse", "motorbike", "person", "pottedplant", "sheep",
# # # 	"sofa", "train", "tvmonitor"]
# # # COLORS = np.random.uniform(0, 255, size=(len(CLASSES), 3))

# # # # ----------------------- FUNCTIONS ----------------------- #

# # # def uploadVideo():
# # #     global filename
# # #     filename = filedialog.askopenfilename(initialdir="videos")
# # #     pathlabel.config(text=filename)
# # #     text.delete('1.0', END)
# # #     text.insert(END, filename+" loaded\n")
# # #     vc = cv2.VideoCapture(filename)
    
# # #     while True:
# # #         ret, frame = vc.read()
# # #         if frame is None:
# # #             break
# # #         frame = imutils.resize(frame, width=500)
# # #         (h, w) = frame.shape[:2]
        
# # #         # Use higher resolution blob for better detection
# # #         blob = cv2.dnn.blobFromImage(frame, 0.007843, (500, 500), 127.5)
# # #         net.setInput(blob)
# # #         detections = net.forward()
        
# # #         for i in np.arange(0, detections.shape[2]):
# # #             confidence = detections[0, 0, i, 2]
            
# # #             # Lower threshold to detect smaller/far objects
# # #             if confidence > 0.15:
# # #                 idx = int(detections[0, 0, i, 1])
# # #                 box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
# # #                 (startX, startY, endX, endY) = box.astype("int")
                
# # #                 label = "{}: {:.2f}%".format(CLASSES[idx], confidence * 100)
# # #                 cv2.rectangle(frame, (startX, startY), (endX, endY), COLORS[idx], 2)
# # #                 y = startY - 15 if startY - 15 > 15 else startY + 15
# # #                 cv2.putText(frame, label, (startX, y),
# # #                             cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLORS[idx], 2)
                
# # #                 text.insert(END, f"{CLASSES[idx]} detected with {confidence*100:.2f}% confidence\n")
        
# # #         cv2.imshow("Frame", frame)
# # #         key = cv2.waitKey(1) & 0xFF
# # #         if key == ord("q"):
# # #             break
        
# # #     vc.release()
# # #     cv2.destroyAllWindows()


# # # def webcamVideo():
# # #     text.delete('1.0', END)
# # #     webcamera = cv2.VideoCapture(0)
# # #     time.sleep(0.25)
    
# # #     oldFrame = None
# # #     while True:
# # #         grab, frame = webcamera.read()
# # #         if not grab:
# # #             break
# # #         frame = imutils.resize(frame, width=500)
# # #         gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
# # #         gray = cv2.GaussianBlur(gray, (21, 21), 0)

# # #         if oldFrame is None:
# # #             oldFrame = gray
# # #             continue
        
# # #         (h, w) = frame.shape[:2]
# # #         blob = cv2.dnn.blobFromImage(frame, 0.007843, (500, 500), 127.5)
# # #         net.setInput(blob)
# # #         detections = net.forward()
        
# # #         for i in np.arange(0, detections.shape[2]):
# # #             confidence = detections[0, 0, i, 2]
# # #             if confidence > 0.15:
# # #                 idx = int(detections[0, 0, i, 1])
# # #                 box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
# # #                 (startX, startY, endX, endY) = box.astype("int")
                
# # #                 label = "{}: {:.2f}%".format(CLASSES[idx], confidence * 100)
# # #                 cv2.rectangle(frame, (startX, startY), (endX, endY), COLORS[idx], 2)
# # #                 y = startY - 15 if startY - 15 > 15 else startY + 15
# # #                 cv2.putText(frame, label, (startX, y),
# # #                             cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLORS[idx], 2)
                
# # #                 text.insert(END, f"{CLASSES[idx]} detected with {confidence*100:.2f}% confidence\n")
        
# # #         cv2.imshow("Frame", frame)
# # #         key = cv2.waitKey(1) & 0xFF
# # #         if key == ord("q"):
# # #             break
    
# # #     webcamera.release()
# # #     cv2.destroyAllWindows()


# # # def closeApp():
# # #     main.destroy()

# # # # Bind the window close button
# # # main.protocol("WM_DELETE_WINDOW", closeApp)

# # # # ----------------------- UI ----------------------- #
# # # font = ('times', 16, 'bold')
# # # title = Label(main, text='Object Tracking Using Python')
# # # title.config(bg='light cyan', fg='pale violet red')  
# # # title.config(font=font)           
# # # title.config(height=3, width=120)       
# # # title.place(x=0, y=5)

# # # font1 = ('times', 14, 'bold')
# # # uploadButton = Button(main, text="Browse System Videos", command=uploadVideo)
# # # uploadButton.place(x=50, y=100)
# # # uploadButton.config(font=font1)  

# # # pathlabel = Label(main)
# # # pathlabel.config(bg='light cyan', fg='pale violet red')  
# # # pathlabel.config(font=font1)           
# # # pathlabel.place(x=460, y=100)

# # # webcamButton = Button(main, text="Start Webcam Video Tracking", command=webcamVideo)
# # # webcamButton.place(x=50, y=150)
# # # webcamButton.config(font=font1) 

# # # exitButton = Button(main, text="Exit", command=closeApp)
# # # exitButton.place(x=330, y=150)
# # # exitButton.config(font=font1) 

# # # font1 = ('times', 12, 'bold')
# # # text = Text(main, height=20, width=150)
# # # scroll = Scrollbar(text)
# # # text.configure(yscrollcommand=scroll.set)
# # # text.place(x=10, y=250)
# # # text.config(font=font1)

# # # main.config(bg='snow3')
# # # main.mainloop()





# # from tkinter import *
# # from tkinter import filedialog
# # import imutils
# # import time
# # import cv2
# # import numpy as np

# # main = Tk()
# # main.title("Object Tracking Using Python")
# # main.geometry("1300x1200")

# # # Load MobileNet SSD model
# # net = cv2.dnn.readNetFromCaffe("MobileNetSSD_deploy.prototxt.txt","MobileNetSSD_deploy.caffemodel")

# # # Original SSD classes
# # SSD_CLASSES = ["background", "aeroplane", "bicycle", "bird", "boat",
# #                "bottle", "bus", "car", "cat", "chair", "cow", "diningtable",
# #                "dog", "horse", "motorbike", "person", "pottedplant", "sheep",
# #                "sofa", "train", "tvmonitor"]

# # # Map SSD classes to major categories
# # CATEGORY_MAP = {
# #     "person": "Human",
# #     "car": "Car",
# #     "bus": "Car",
# #     "train": "Car",
# #     "motorbike": "Car",
# #     "bicycle": "Bike",
# #     "cat": "Animal",
# #     "dog": "Animal",
# #     "cow": "Animal",
# #     "horse": "Animal",
# #     "sheep": "Animal",
# #     "bird": "Bird"
# # }

# # COLORS = {
# #     "Human": (0, 0, 255),
# #     "Car": (255, 0, 0),
# #     "Bike": (0, 255, 0),
# #     "Animal": (0, 255, 255),
# #     "Bird": (255, 0, 255)
# # }

# # def uploadVideo():
# #     global filename
# #     filename = filedialog.askopenfilename(initialdir="videos")
# #     pathlabel.config(text=filename)
# #     text.delete('1.0', END)
# #     text.insert(END, filename + " loaded\n")
    
# #     vc = cv2.VideoCapture(filename)
# #     while True:
# #         ret, frame = vc.read()
# #         if frame is None:
# #             break
# #         frame = imutils.resize(frame, width=500)
# #         (h, w) = frame.shape[:2]
# #         blob = cv2.dnn.blobFromImage(frame, 0.007843, (500, 500), 127.5)
# #         net.setInput(blob)
# #         detections = net.forward()
        
# #         for i in range(detections.shape[2]):
# #             confidence = detections[0,0,i,2]
# #             if confidence > 0.15:
# #                 idx = int(detections[0,0,i,1])
# #                 class_name = SSD_CLASSES[idx]
# #                 if class_name in CATEGORY_MAP:
# #                     category = CATEGORY_MAP[class_name]
# #                     box = detections[0,0,i,3:7] * np.array([w, h, w, h])
# #                     (startX, startY, endX, endY) = box.astype("int")
# #                     label = f"{category}: {confidence*100:.2f}%"
# #                     cv2.rectangle(frame, (startX, startY), (endX, endY), COLORS[category], 2)
# #                     y = startY - 15 if startY - 15 > 15 else startY + 15
# #                     cv2.putText(frame, label, (startX, y), cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLORS[category], 2)
# #                     text.insert(END, f"{category} detected with {confidence*100:.2f}% confidence\n")
        
# #         cv2.imshow("Frame", frame)
# #         key = cv2.waitKey(1) & 0xFF
# #         if key == ord("q"):
# #             break
    
# #     vc.release()
# #     cv2.destroyAllWindows()

# # def webcamVideo():
# #     text.delete('1.0', END)
# #     webcamera = cv2.VideoCapture(0)
# #     time.sleep(0.25)
    
# #     while True:
# #         grab, frame = webcamera.read()
# #         if not grab:
# #             break
# #         frame = imutils.resize(frame, width=500)
# #         (h, w) = frame.shape[:2]
# #         blob = cv2.dnn.blobFromImage(frame, 0.007843, (500, 500), 127.5)
# #         net.setInput(blob)
# #         detections = net.forward()
        
# #         for i in range(detections.shape[2]):
# #             confidence = detections[0,0,i,2]
# #             if confidence > 0.15:
# #                 idx = int(detections[0,0,i,1])
# #                 class_name = SSD_CLASSES[idx]
# #                 if class_name in CATEGORY_MAP:
# #                     category = CATEGORY_MAP[class_name]
# #                     box = detections[0,0,i,3:7] * np.array([w, h, w, h])
# #                     (startX, startY, endX, endY) = box.astype("int")
# #                     label = f"{category}: {confidence*100:.2f}%"
# #                     cv2.rectangle(frame, (startX, startY), (endX, endY), COLORS[category], 2)
# #                     y = startY - 15 if startY - 15 > 15 else startY + 15
# #                     cv2.putText(frame, label, (startX, y), cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLORS[category], 2)
# #                     text.insert(END, f"{category} detected with {confidence*100:.2f}% confidence\n")
        
# #         cv2.imshow("Frame", frame)
# #         key = cv2.waitKey(1) & 0xFF
# #         if key == ord("q"):
# #             break
    
# #     webcamera.release()
# #     cv2.destroyAllWindows()

# # def closeApp():
# #     main.destroy()

# # main.protocol("WM_DELETE_WINDOW", closeApp)

# # # ------------------ UI ------------------ #
# # font = ('times', 16, 'bold')
# # title = Label(main, text='Object Tracking Using Python')
# # title.config(bg='light cyan', fg='pale violet red')  
# # title.config(font=font)           
# # title.config(height=3, width=120)       
# # title.place(x=0, y=5)

# # font1 = ('times', 14, 'bold')
# # uploadButton = Button(main, text="Browse System Videos", command=uploadVideo)
# # uploadButton.place(x=50, y=100)
# # uploadButton.config(font=font1)  

# # pathlabel = Label(main)
# # pathlabel.config(bg='light cyan', fg='pale violet red')  
# # pathlabel.config(font=font1)           
# # pathlabel.place(x=460, y=100)

# # webcamButton = Button(main, text="Start Webcam Video Tracking", command=webcamVideo)
# # webcamButton.place(x=50, y=150)
# # webcamButton.config(font=font1) 

# # exitButton = Button(main, text="Exit", command=closeApp)
# # exitButton.place(x=330, y=150)
# # exitButton.config(font=font1) 

# # font1 = ('times', 12, 'bold')
# # text = Text(main, height=20, width=150)
# # scroll = Scrollbar(text)
# # text.configure(yscrollcommand=scroll.set)
# # text.place(x=10, y=250)
# # text.config(font=font1)

# # main.config(bg='snow3')
# # main.mainloop()


# from tkinter import *
# from tkinter import filedialog
# import imutils
# import time
# import cv2
# import numpy as np

# # ------------------ MAIN WINDOW ------------------ #
# main = Tk()
# main.title("Object Tracking Using Python")
# main.geometry("1300x1200")

# # Load MobileNet SSD model
# net = cv2.dnn.readNetFromCaffe("MobileNetSSD_deploy.prototxt.txt",
#                                "MobileNetSSD_deploy.caffemodel")

# # Original SSD classes
# SSD_CLASSES = ["background", "aeroplane", "bicycle", "bird", "boat",
#                "bottle", "bus", "car", "cat", "chair", "cow", "diningtable",
#                "dog", "horse", "motorbike", "person", "pottedplant", "sheep",
#                "sofa", "train", "tvmonitor"]

# # Map SSD classes to requested major categories
# CATEGORY_MAP = {
#     "person": "Humans",
#     "car": "Cars",
#     "bus": "Cars",
#     "motorbike": "Cars",
#     "bicycle": "Bikes",
#     "train": "Train",
#     "aeroplane": "Aeroplanes",
#     "bird": "Birds",
#     "cat": "Animals",
#     "dog": "Animals",
#     "cow": "Animals",
#     "horse": "Animals",
#     "sheep": "Animals",
#     "pottedplant": "Tree",
#     # "sofa" and "diningtable" could represent Houses if needed
# }

# # Assign colors for categories
# COLORS = {
#     "Humans": (0, 0, 255),
#     "Cars": (255, 0, 0),
#     "Bikes": (0, 255, 0),
#     "Train": (255, 255, 0),
#     "Aeroplanes": (255, 0, 255),
#     "Birds": (0, 255, 255),
#     "Animals": (128, 0, 128),
#     "Tree": (0, 128, 0)
# }

# # ------------------ FUNCTIONS ------------------ #
# def uploadVideo():
#     global filename
#     filename = filedialog.askopenfilename(initialdir="videos")
#     pathlabel.config(text=filename)
#     text.delete('1.0', END)
#     text.insert(END, filename + " loaded\n")

#     vc = cv2.VideoCapture(filename)
#     while True:
#         ret, frame = vc.read()
#         if frame is None:
#             break
#         frame = imutils.resize(frame, width=500)
#         (h, w) = frame.shape[:2]
#         blob = cv2.dnn.blobFromImage(frame, 0.007843, (500, 500), 127.5)
#         net.setInput(blob)
#         detections = net.forward()

#         for i in range(detections.shape[2]):
#             confidence = detections[0,0,i,2]
#             if confidence > 0.15:
#                 idx = int(detections[0,0,i,1])
#                 class_name = SSD_CLASSES[idx]
#                 if class_name in CATEGORY_MAP:
#                     category = CATEGORY_MAP[class_name]
#                     box = detections[0,0,i,3:7] * np.array([w, h, w, h])
#                     (startX, startY, endX, endY) = box.astype("int")
#                     label = f"{category}: {confidence*100:.2f}%"
#                     cv2.rectangle(frame, (startX, startY), (endX, endY), COLORS[category], 2)
#                     y = startY - 15 if startY - 15 > 15 else startY + 15
#                     cv2.putText(frame, label, (startX, y), cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLORS[category], 2)
#                     text.insert(END, f"{category} detected with {confidence*100:.2f}% confidence\n")

#         cv2.imshow("Frame", frame)
#         key = cv2.waitKey(1) & 0xFF
#         if key == ord("q"):
#             break

#     vc.release()
#     cv2.destroyAllWindows()

# def webcamVideo():
#     text.delete('1.0', END)
#     webcamera = cv2.VideoCapture(0)
#     time.sleep(0.25)

#     while True:
#         grab, frame = webcamera.read()
#         if not grab:
#             break
#         frame = imutils.resize(frame, width=500)
#         (h, w) = frame.shape[:2]
#         blob = cv2.dnn.blobFromImage(frame, 0.007843, (500, 500), 127.5)
#         net.setInput(blob)
#         detections = net.forward()

#         for i in range(detections.shape[2]):
#             confidence = detections[0,0,i,2]
#             if confidence > 0.15:
#                 idx = int(detections[0,0,i,1])
#                 class_name = SSD_CLASSES[idx]
#                 if class_name in CATEGORY_MAP:
#                     category = CATEGORY_MAP[class_name]
#                     box = detections[0,0,i,3:7] * np.array([w, h, w, h])
#                     (startX, startY, endX, endY) = box.astype("int")
#                     label = f"{category}: {confidence*100:.2f}%"
#                     cv2.rectangle(frame, (startX, startY), (endX, endY), COLORS[category], 2)
#                     y = startY - 15 if startY - 15 > 15 else startY + 15
#                     cv2.putText(frame, label, (startX, y), cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLORS[category], 2)
#                     text.insert(END, f"{category} detected with {confidence*100:.2f}% confidence\n")

#         cv2.imshow("Frame", frame)
#         key = cv2.waitKey(1) & 0xFF
#         if key == ord("q"):
#             break

#     webcamera.release()
#     cv2.destroyAllWindows()

# def closeApp():
#     main.destroy()

# main.protocol("WM_DELETE_WINDOW", closeApp)

# # ------------------ UI ------------------ #
# font = ('times', 16, 'bold')
# title = Label(main, text='Object Tracking Using Python')
# title.config(bg='light cyan', fg='pale violet red')
# title.config(font=font)
# title.config(height=3, width=120)
# title.place(x=0, y=5)

# font1 = ('times', 14, 'bold')
# uploadButton = Button(main, text="Browse System Videos", command=uploadVideo)
# uploadButton.place(x=50, y=100)
# uploadButton.config(font=font1)

# pathlabel = Label(main)
# pathlabel.config(bg='light cyan', fg='pale violet red')
# pathlabel.config(font=font1)
# pathlabel.place(x=460, y=100)

# webcamButton = Button(main, text="Start Webcam Video Tracking", command=webcamVideo)
# webcamButton.place(x=50, y=150)
# webcamButton.config(font=font1)

# exitButton = Button(main, text="Exit", command=closeApp)
# exitButton.place(x=330, y=150)
# exitButton.config(font=font1)

# font1 = ('times', 12, 'bold')
# text = Text(main, height=20, width=150)
# scroll = Scrollbar(text)
# text.configure(yscrollcommand=scroll.set)
# text.place(x=10, y=250)
# text.config(font=font1)

# main.config(bg='snow3')
# main.mainloop()











# from tkinter import messagebox
# from tkinter import *
# from tkinter import simpledialog
# import tkinter
# from tkinter import filedialog
# from tkinter.filedialog import askopenfilename
# import imutils
# import time
# import cv2
# import numpy as np

# main = tkinter.Tk()
# main.title("Object Tracking Using Python")
# main.geometry("1300x1200")

# # Load MobileNet SSD model
# net = cv2.dnn.readNetFromCaffe("MobileNetSSD_deploy.prototxt.txt","MobileNetSSD_deploy.caffemodel")

# global filename
# global train
# global ga_acc, bat_acc, bee_acc
# global classifier

# # Object classes
# CLASSES = ["background", "aeroplane", "bicycle", "bird", "boat",
# 	"bottle", "bus", "car", "cat", "chair", "cow", "diningtable",
# 	"dog", "horse", "motorbike", "person", "pottedplant", "sheep",
# 	"sofa", "train", "tvmonitor"]
# COLORS = np.random.uniform(0, 255, size=(len(CLASSES), 3))

# # ----------------------- FUNCTIONS ----------------------- #

# def uploadVideo():
#     global filename
#     filename = filedialog.askopenfilename(initialdir="videos")
#     pathlabel.config(text=filename)
#     text.delete('1.0', END)
#     text.insert(END, filename+" loaded\n")
#     vc = cv2.VideoCapture(filename)
    
#     while True:
#         ret, frame = vc.read()
#         if frame is None:
#             break
#         frame = imutils.resize(frame, width=500)
#         (h, w) = frame.shape[:2]
#         blob = cv2.dnn.blobFromImage(cv2.resize(frame, (300, 300)), 0.007843, (300, 300), 127.5)
#         net.setInput(blob)
#         detections = net.forward()
        
#         for i in np.arange(0, detections.shape[2]):
#             confidence = detections[0, 0, i, 2]
#             if confidence > 0.2:
#                 idx = int(detections[0, 0, i, 1])
#                 box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
#                 (startX, startY, endX, endY) = box.astype("int")
                
#                 if (confidence * 100) > 50:
#                     label = "{}: {:.2f}%".format(CLASSES[idx], confidence * 100)
#                     cv2.rectangle(frame, (startX, startY), (endX, endY), COLORS[idx], 2)
#                     y = startY - 15 if startY - 15 > 15 else startY + 15
#                     cv2.putText(frame, label, (startX, y),
#                                 cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLORS[idx], 2)
#                     text.insert(END, f"{CLASSES[idx]} detected with {confidence*100:.2f}% confidence\n")
        
#         cv2.imshow("Frame", frame)
#         key = cv2.waitKey(1) & 0xFF
#         if key == ord("q"):
#             break
        
#     vc.release()
#     cv2.destroyAllWindows()


# def webcamVideo():
#     text.delete('1.0', END)
#     webcamera = cv2.VideoCapture(0)
#     time.sleep(0.25)
    
#     oldFrame = None
#     while True:
#         grab, frame = webcamera.read()
#         if not grab:
#             break
#         frame = imutils.resize(frame, width=500)
#         gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
#         gray = cv2.GaussianBlur(gray, (21, 21), 0)

#         if oldFrame is None:
#             oldFrame = gray
#             continue
        
#         (h, w) = frame.shape[:2]
#         blob = cv2.dnn.blobFromImage(cv2.resize(frame, (300, 300)), 0.007843, (300, 300), 127.5)
#         net.setInput(blob)
#         detections = net.forward()
        
#         for i in np.arange(0, detections.shape[2]):
#             confidence = detections[0, 0, i, 2]
#             if confidence > 0.2:
#                 idx = int(detections[0, 0, i, 1])
#                 box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
#                 (startX, startY, endX, endY) = box.astype("int")
                
#                 if (confidence * 100) > 50:
#                     label = "{}: {:.2f}%".format(CLASSES[idx], confidence * 100)
#                     cv2.rectangle(frame, (startX, startY), (endX, endY), COLORS[idx], 2)
#                     y = startY - 15 if startY - 15 > 15 else startY + 15
#                     cv2.putText(frame, label, (startX, y),
#                                 cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLORS[idx], 2)
#                     text.insert(END, f"{CLASSES[idx]} detected with {confidence*100:.2f}% confidence\n")
        
#         cv2.imshow("Frame", frame)
#         key = cv2.waitKey(1) & 0xFF
#         if key == ord("q"):
#             break
    
#     webcamera.release()
#     cv2.destroyAllWindows()


# def closeApp():
#     main.destroy()

# # Bind the window close button
# main.protocol("WM_DELETE_WINDOW", closeApp)

# # ----------------------- UI ----------------------- #
# font = ('times', 16, 'bold')
# title = Label(main, text='Object Tracking Using Python')
# title.config(bg='light cyan', fg='pale violet red')  
# title.config(font=font)           
# title.config(height=3, width=120)       
# title.place(x=0, y=5)

# font1 = ('times', 14, 'bold')
# uploadButton = Button(main, text="Browse System Videos", command=uploadVideo)
# uploadButton.place(x=50, y=100)
# uploadButton.config(font=font1)  

# pathlabel = Label(main)
# pathlabel.config(bg='light cyan', fg='pale violet red')  
# pathlabel.config(font=font1)           
# pathlabel.place(x=460, y=100)

# webcamButton = Button(main, text="Start Webcam Video Tracking", command=webcamVideo)
# webcamButton.place(x=50, y=150)
# webcamButton.config(font=font1) 

# exitButton = Button(main, text="Exit", command=closeApp)
# exitButton.place(x=330, y=150)
# exitButton.config(font=font1) 

# font1 = ('times', 12, 'bold')
# text = Text(main, height=20, width=150)
# scroll = Scrollbar(text)
# text.configure(yscrollcommand=scroll.set)
# text.place(x=10, y=250)
# text.config(font=font1)

# main.config(bg='snow3')
# main.mainloop()




from tkinter import *
from tkinter import filedialog
import imutils
import time
import cv2
import numpy as np

main = Tk()
main.title("Object Tracking Using Python")
main.geometry("1300x1200")

# Load MobileNet SSD model
net = cv2.dnn.readNetFromCaffe("MobileNetSSD_deploy.prototxt.txt",
                               "MobileNetSSD_deploy.caffemodel")

# Original SSD classes
SSD_CLASSES = ["background", "aeroplane", "bicycle", "bird", "boat",
               "bottle", "bus", "car", "cat", "chair", "cow", "diningtable",
               "dog", "horse", "motorbike", "person", "pottedplant", "sheep",
               "sofa", "train", "tvmonitor"]

# Map SSD classes to requested categories
CATEGORY_MAP = {
    "person": "Person",
    "car": "Car",
    # "bus": "Truck",        # Using bus/motorbike as proxy for truck
    # "motorbike": "Truck",
    "bicycle": "Bicycle",
    "train": "Train",
    "aeroplane": "Aeroplane",
    "bird": "Bird",
    "cat": "Animal",
    "dog": "Animal",
    "cow": "Animal",
    "horse": "Animal",
    "sheep": "Animal",
    "pottedplant": "Tree"
}

# Assign colors for categories
COLORS = {
    "Person": (0, 0, 255),
    "Car": (255, 0, 0),
    "Truck": (0, 128, 255),
    "Bicycle": (0, 255, 0),
    "Train": (255, 255, 0),
    "Aeroplane": (255, 0, 255),
    "Bird": (0, 255, 255),
    "Animal": (128, 0, 128),
    "Tree": (0, 128, 0)
}

def uploadVideo():
    global filename
    filename = filedialog.askopenfilename(initialdir="videos")
    pathlabel.config(text=filename)
    text.delete('1.0', END)
    text.insert(END, filename + " loaded\n")

    vc = cv2.VideoCapture(filename)
    while True:
        ret, frame = vc.read()
        if frame is None:
            break
        frame = imutils.resize(frame, width=500)
        (h, w) = frame.shape[:2]
        blob = cv2.dnn.blobFromImage(frame, 0.007843, (300, 300), 127.5)
        net.setInput(blob)
        detections = net.forward()

        for i in range(detections.shape[2]):
            confidence = detections[0, 0, i, 2]
            if confidence > 0.2:
                idx = int(detections[0, 0, i, 1])
                class_name = SSD_CLASSES[idx]
                if class_name in CATEGORY_MAP:
                    category = CATEGORY_MAP[class_name]
                    box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
                    (startX, startY, endX, endY) = box.astype("int")
                    label = f"{category}: {confidence*100:.2f}%"
                    cv2.rectangle(frame, (startX, startY), (endX, endY), COLORS[category], 2)
                    y = startY - 15 if startY - 15 > 15 else startY + 15
                    cv2.putText(frame, label, (startX, y),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLORS[category], 2)
                    text.insert(END, f"{category} detected with {confidence*100:.2f}% confidence\n")

        cv2.imshow("Frame", frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break

    vc.release()
    cv2.destroyAllWindows()

def webcamVideo():
    text.delete('1.0', END)
    webcamera = cv2.VideoCapture(0)
    time.sleep(0.25)

    while True:
        grab, frame = webcamera.read()
        if not grab:
            break
        frame = imutils.resize(frame, width=500)
        (h, w) = frame.shape[:2]
        blob = cv2.dnn.blobFromImage(frame, 0.007843, (300, 300), 127.5)
        net.setInput(blob)
        detections = net.forward()

        for i in range(detections.shape[2]):
            confidence = detections[0, 0, i, 2]
            if confidence > 0.2:
                idx = int(detections[0, 0, i, 1])
                class_name = SSD_CLASSES[idx]
                if class_name in CATEGORY_MAP:
                    category = CATEGORY_MAP[class_name]
                    box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
                    (startX, startY, endX, endY) = box.astype("int")
                    label = f"{category}: {confidence*100:.2f}%"
                    cv2.rectangle(frame, (startX, startY), (endX, endY), COLORS[category], 2)
                    y = startY - 15 if startY - 15 > 15 else startY + 15
                    cv2.putText(frame, label, (startX, y),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLORS[category], 2)
                    text.insert(END, f"{category} detected with {confidence*100:.2f}% confidence\n")

        cv2.imshow("Frame", frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break

    webcamera.release()
    cv2.destroyAllWindows()

def closeApp():
    main.destroy()

main.protocol("WM_DELETE_WINDOW", closeApp)

# ----------------------- UI ----------------------- #
font = ('times', 16, 'bold')
title = Label(main, text='Object Tracking Using Python')
title.config(bg='light cyan', fg='pale violet red')
title.config(font=font)
title.config(height=3, width=120)
title.place(x=0, y=5)

font1 = ('times', 14, 'bold')
uploadButton = Button(main, text="Browse System Videos", command=uploadVideo)
uploadButton.place(x=50, y=100)
uploadButton.config(font=font1)

pathlabel = Label(main)
pathlabel.config(bg='light cyan', fg='pale violet red')
pathlabel.config(font=font1)
pathlabel.place(x=460, y=100)

webcamButton = Button(main, text="Start Webcam Video Tracking", command=webcamVideo)
webcamButton.place(x=50, y=150)
webcamButton.config(font=font1)

exitButton = Button(main, text="Exit", command=closeApp)
exitButton.place(x=330, y=150)
exitButton.config(font=font1)

font1 = ('times', 12, 'bold')
text = Text(main, height=20, width=150)
scroll = Scrollbar(text)
text.configure(yscrollcommand=scroll.set)
text.place(x=10, y=250)
text.config(font=font1)

main.config(bg='snow3')
main.mainloop()
