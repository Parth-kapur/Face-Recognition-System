from tkinter import*
from tkinter import ttk 
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import csv
import numpy as np
from tkinter import filedialog

mydata=[]
class Attendance:  
    def __init__(self, root):
        self.root = root
        self.root.geometry("1600x900+0+0")
        self.root.title("Face Recognition System")
        title_label = Label(self.root, text="ATTENDANCE", font=("Times New Roman", 40, "bold"), bg="white", fg="green")
        title_label.place(x=0, y=0, width=1600, height=60)

 
        #===========variables===================
        self.var_Course=StringVar()
        self.var_Std_id=StringVar()
        self.var_Name=StringVar()
        self.var_Roll_no=StringVar()
        self.var_Date=StringVar()
        self.var_Time=StringVar()


        img = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\attendance.jpg")
        img = img.resize((800, 220), Image.NEAREST)
        self.photoimg = ImageTk.PhotoImage(img)

        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=800, y=60, width=800, height=220)

        # Image 2
        img2 = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\attendance2.png")
        img2 = img2.resize((800, 220), Image.NEAREST)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        f_lbl2 = Label(self.root, image=self.photoimg2)  # Use f_lbl2 for clarity
        f_lbl2.place(x=0, y=60, width=800, height=220)

        #main frame 
        main_frame = Frame(self.root, bd=2,bg="white")
        main_frame.place(x=0, y=280, width=1600, height=600)

        #left label frame
        left_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Student Attendance Details", font=("Times New Roman", 12, "bold"))
        left_frame.place(x=10, y=10, width=780, height=580)

        leftin_frame = Frame(left_frame, bd=2,relief=RIDGE,bg="white")
        leftin_frame.place(x=20, y=20, width=700, height=500)


        #student id

        sid_label=Label(leftin_frame, text="Student Id", font=("Times New Roman", 12, "bold"),bg="white")
        sid_label.grid(row=0,column=1,padx=50,pady=20,sticky=W)

        sid_entry=ttk.Entry(leftin_frame,width=30,textvariable=self.var_Std_id,font=("Times New Roman", 12, "bold"))
        sid_entry.grid(row=0,column=3,padx=50,pady=20,sticky=W)

        #Student Name
        sn_label=Label(leftin_frame, text="Student Name", font=("Times New Roman", 12, "bold"),bg="white")
        sn_label.grid(row=1,column=1,padx=50,pady=20,sticky=W)

        sn_entry=ttk.Entry(leftin_frame,width=30,textvariable=self.var_Name,font=("Times New Roman", 12, "bold"))
        sn_entry.grid(row=1,column=3,padx=50,pady=20,sticky=W)


        #Roll No
        roll_label=Label(leftin_frame, text="Roll No", font=("Times New Roman", 12, "bold"),bg="white")
        roll_label.grid(row=2,column=1,padx=50,pady=20,sticky=W)

        roll_entry=ttk.Entry(leftin_frame,width=30,textvariable=self.var_Roll_no,font=("Times New Roman", 12, "bold"))
        roll_entry.grid(row=2,column=3,padx=50,pady=20,sticky=W)



        
        date_label=Label(leftin_frame, text="Course", font=("Times New Roman", 12, "bold"),bg="white")
        date_label.grid(row=3,column=1,padx=50,pady=20,sticky=W)

        date_entry=ttk.Entry(leftin_frame,width=30,textvariable=self.var_Course,font=("Times New Roman", 12, "bold"))
        date_entry.grid(row=3,column=3,padx=50,pady=20,sticky=W)


        #Time
        time_label=Label(leftin_frame, text="Time", font=("Times New Roman", 12, "bold"),bg="white")
        time_label.grid(row=4,column=1,padx=50,pady=20,sticky=W)

        time_entry=ttk.Entry(leftin_frame,width=30,textvariable=self.var_Time,font=("Times New Roman", 12, "bold"))
        time_entry.grid(row=4,column=3,padx=50,pady=20,sticky=W)

        
        status_label=Label(leftin_frame, text="Date", font=("Times New Roman", 12, "bold"),bg="white")
        status_label.grid(row=5,column=1,padx=50,pady=20,sticky=W)

        status_entry=ttk.Entry(leftin_frame,width=30,textvariable=self.var_Date,font=("Times New Roman", 12, "bold"))
        status_entry.grid(row=5,column=3,padx=50,pady=20,sticky=W)



        #button Frame
        bttn_frame = LabelFrame(leftin_frame, bd=2, bg="white", relief=RIDGE)
        bttn_frame.place(x=5, y=400, width=680, height=80)


        expt_bttn=Button(bttn_frame,text="Export",command=self.exportcsv,width=18,font=("Times New Roman", 12, "bold"),bg="green",fg="white")
        expt_bttn.grid(row=0,column=0,padx=100)


        imp_bttn=Button(bttn_frame,text="Import",command=self.importCsv,width=18,font=("Times New Roman", 12, "bold"),bg="green",fg="white")
        imp_bttn.grid(row=0,column=2,padx=70)



        #right label frame
        right_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Student Details", font=("Times New Roman", 12, "bold"))
        right_frame.place(x=810, y=10, width=780, height=580)


        rightin_frame = Frame(right_frame, bd=2,relief=RIDGE,bg="white")
        rightin_frame.place(x=20, y=20, width=700, height=500)


        table_frame = LabelFrame(rightin_frame, bd=2, bg="white", relief=RIDGE, text="Table", font=("Times New Roman", 12, "bold"))
        table_frame.place(x=5, y=10, width=680, height=460)

        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

        self.Att_table = ttk.Treeview(
            table_frame,
            column=("Id", "Roll No", "Name", "Course", "Time", "Date","Status"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.Att_table.xview)
        scroll_y.config(command=self.Att_table.yview)
        # Configure headings
        self.Att_table.heading("Id", text="Student Id")
        self.Att_table.heading("Roll No", text="Roll_No")
        self.Att_table.heading("Name", text="Name")  
        self.Att_table.heading("Course", text="Course")
        self.Att_table.heading("Time", text="Time")
        self.Att_table.heading("Date", text="Date")
        self.Att_table.heading("Status", text="Status")

        self.Att_table.column("Id",width=100)
        self.Att_table.column("Roll No",width=100)
        self.Att_table.column("Name",width=100)
        self.Att_table.column("Course",width=100)
        self.Att_table.column("Time",width=100)
        self.Att_table.column("Date",width=100)
        self.Att_table.column("Status",width=100)



        


        # Show columns
        self.Att_table["show"] = "headings"
        self.Att_table.pack(fill=BOTH, expand=1)


        self.Att_table.bind("<ButtonRelease>",self.getcursor)
    #================Fetch Data====================
    def fetchdata(self,rows):
            self.Att_table.delete(*self.Att_table.get_children())
            for i in rows:
                self.Att_table.insert("",END,values=i)

    #===========import====================
    def importCsv(self):
        global mydata
        try:
            fln = filedialog.askopenfilename(
                initialdir=os.getcwd(),
                title="Open CSV",
                filetypes=(("CSV File", "*.csv"), ("All Files", "*.*")),
                parent=self.root
            )
            with open(fln, newline='') as myfile:
                csvread = csv.reader(myfile, delimiter=",") 
                for i in csvread:
                    mydata.append(i)
                self.fetchdata(mydata) 
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {e}")


    def exportcsv(self):
        try:
            if len(mydata)<1:
                messagebox.showerror("No Data","No data found",parent=self.root)
                return False
            fln = filedialog.asksaveasfilename(
                initialdir=os.getcwd(),
                title="Open CSV",
                filetypes=(("CSV File", "*.csv"), ("All Files", "*.*")),
                parent=self.root
            ) 
            with open(fln,mode="w",newline="") as myfile:
                exportw=csv.writer(myfile,delimiter=",")
                for i in mydata:
                    exportw.writerow(i)
                messagebox.showinfo("Data Export","Data Exported to"+os.path.basename(fln)+"Successfully")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {e}")

    def getcursor(self,e=""):
        cursor_row=self.Att_table.focus()
        content=self.Att_table.item(cursor_row)  
        rows=content['values']
        self.var_Std_id.set(rows[0])
        self.var_Roll_no.set(rows[1])
        self.var_Name.set(rows[2])
        self.var_Course.set(rows[3])
        self.var_Time.set(rows[4])
        self.var_Date.set(rows[5])          
    

        







if __name__ == "__main__":
    root = Tk()
    obj = Attendance(root)
    root.mainloop()
