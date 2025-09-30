from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from student import Student
import os
from train import Train
from face_recognition_app import Face_recognition
from attendance import Attendance
from help import HelpDesk
from developer import Developer


class Face_Recognition_system:
    def  __init__(self,root):
        self.root=root
        self.root.geometry("1600x900+0+0")
        self.root.title("Face Recorgnition System")
       
       
        #background image
        img2 = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\background.jpg")
        img2 = img2.resize((1660, 890), Image.NEAREST)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        bg_img = Label(self.root, image=self.photoimg2)
        bg_img.place(x=0, y=0, width=1600, height=890)
        #logo graphic era
        img = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\logo1.jpg")
        img = img.resize((200, 200), Image.NEAREST)
        self.photoimg = ImageTk.PhotoImage(img)

        f_lbl=Label(self.root,image=self.photoimg)
        f_lbl.place(x=700,y=0,width=200,height=200)

        #title
        t_lbl=Label(bg_img,text="Face Recoginization System",font=("times new roman",40,"bold"),bg="white",fg="red")
        t_lbl.place(x=0,y=220,width=1600,height=60)
        #student detail
        img3 = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\studentdetail.jpg")
        img3 = img3.resize((200, 200), Image.NEAREST)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        b1=Button(bg_img,image=self.photoimg3,command=self.student_details,cursor="hand2")
        b1.place(x=200,y=300,width=220,height=220)        

        b1_1=Button(bg_img,text="Student Details",command=self.student_details,cursor="hand2",font=("times new roman",15,"bold"),bg="blue",fg="white")
        b1_1.place(x=200,y=500,width=220,height=40)

        #detection
        img4 = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\detect.jpg")
        img4 = img4.resize((200, 200), Image.NEAREST)
        self.photoimg4 = ImageTk.PhotoImage(img4)

        b2=Button(bg_img,image=self.photoimg4,cursor="hand2",command=self.Face_data)
        b2.place(x=550,y=300,width=220,height=220)        

        b2_1=Button(bg_img,text="Face Detector",cursor="hand2",command=self.Face_data,font=("times new roman",15,"bold"),bg="blue",fg="white")
        b2_1.place(x=550,y=500,width=220,height=40)

        #attendance
        img5 = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\attendance.jpg")
        img5 = img5.resize((200, 200), Image.NEAREST)
        self.photoimg5 = ImageTk.PhotoImage(img5)

        b3=Button(bg_img,image=self.photoimg5,cursor="hand2",command=self.attendance_mark)
        b3.place(x=900,y=300,width=220,height=220)        

        b3_1=Button(bg_img,text="attendance",cursor="hand2",command=self.attendance_mark,font=("times new roman",15,"bold"),bg="blue",fg="white")
        b3_1.place(x=900,y=500,width=220,height=40)
       
        #help desk
        img6 = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\help.jpg")
        img6 = img6.resize((200, 200), Image.NEAREST)
        self.photoimg6 = ImageTk.PhotoImage(img6)

        b4=Button(bg_img,image=self.photoimg6,cursor="hand2",command=self.Help_Desk)
        b4.place(x=1250,y=300,width=220,height=220)        

        b4_1=Button(bg_img,text="Help Desk",cursor="hand2",command=self.Help_Desk,font=("times new roman",15,"bold"),bg="blue",fg="white")
        b4_1.place(x=1250,y=500,width=220,height=40)

        #train data 
        img7 = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\train.jpg")
        img7 = img7.resize((200, 200), Image.NEAREST)
        self.photoimg7 = ImageTk.PhotoImage(img7)

        b5=Button(bg_img,image=self.photoimg7,cursor="hand2",command=self.Train_data)
        b5.place(x=200,y=600,width=220,height=220)        

        b5_1=Button(bg_img,text="Train Data",cursor="hand2",command=self.Train_data,font=("times new roman",15,"bold"),bg="blue",fg="white")
        b5_1.place(x=200,y=780,width=220,height=40)

        #photos
        img8 = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\photos.jpg")
        img8 = img8.resize((200, 200), Image.NEAREST)
        self.photoimg8 = ImageTk.PhotoImage(img8)

        b6=Button(bg_img,image=self.photoimg8,cursor="hand2",command=self.open_img)
        b6.place(x=550,y=600,width=220,height=220)        

        b6_1=Button(bg_img,text="Photos",cursor="hand2",command=self.open_img,font=("times new roman",15,"bold"),bg="blue",fg="white")
        b6_1.place(x=550,y=780,width=220,height=40)

        #developer
        img9 = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\dvelop.jpg")
        img9 = img9.resize((200, 200), Image.NEAREST)
        self.photoimg9 = ImageTk.PhotoImage(img9)

        b7=Button(bg_img,image=self.photoimg9,cursor="hand2",command=self.Dev)
        b7.place(x=900,y=600,width=220,height=220)        

        b7_1=Button(bg_img,text="Developer",cursor="hand2",command=self.Dev,font=("times new roman",15,"bold"),bg="blue",fg="white")
        b7_1.place(x=900,y=780,width=220,height=40)


        #exit
        img10 = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\exit.jpg")
        img10 = img10.resize((200, 200), Image.NEAREST)
        self.photoimg10 = ImageTk.PhotoImage(img10)

        b8=Button(bg_img,image=self.photoimg10,cursor="hand2",command=self.exit_system)
        b8.place(x=1250,y=600,width=220,height=220)        

        b8_1=Button(bg_img,text="Exit",cursor="hand2",command=self.exit_system,font=("times new roman",15,"bold"),bg="blue",fg="white")
        b8_1.place(x=1250,y=780,width=220,height=40)


    #=================================Fuction buttons===========================

    
    def open_img(self):
        os.startfile("Data")

    
    def student_details(self):
        self.new_window=Toplevel(self.root)
        self.app=Student(self.new_window)

    def Train_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Train(self.new_window)

    def Face_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Face_recognition(self.new_window)



    def attendance_mark(self):
        self.new_window=Toplevel(self.root)
        self.app=Attendance(self.new_window)
    


    def Help_Desk(self):
        self.new_window=Toplevel(self.root)
        self.app=HelpDesk(self.new_window)

    def Dev(self):
        self.new_window=Toplevel(self.root)
        self.app=Developer(self.new_window)
    
    def exit_system(self):
        self.root.destroy()





if __name__ =="__main__":
    root=Tk()
    obj=Face_Recognition_system(root)
    root.mainloop()

