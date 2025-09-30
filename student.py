from tkinter import*
from tkinter import ttk  # Optional for themed widgets (if needed)
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2

class Student:  # Class names should use PascalCase
    def __init__(self, root):
        self.root = root
        self.root.geometry("1600x900+0+0")
        self.root.title("Face Recognition System")

        # ====================== variable ========================
        self.var_dept=StringVar()
        self.var_course=StringVar()
        self.var_year=StringVar()
        self.var_sem=StringVar()
        self.var_std_id=StringVar()
        self.var_name=StringVar()
        self.var_roll_no=StringVar()
        self.var_sec=StringVar()
        self.var_mail=StringVar()
        self.var_gender=StringVar()

  
        # Background image
        img2 = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\background.jpg")
        img2 = img2.resize((1660, 890), Image.NEAREST)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        bg_img = Label(self.root, image=self.photoimg2)
        bg_img.place(x=0, y=0, width=1600, height=890)

        # Image 1
        img = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\studentdetail.jpg")
        img = img.resize((550, 220), Image.NEAREST)
        self.photoimg = ImageTk.PhotoImage(img)

        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=550, height=220)

        # Image 2
        img2 = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\student2.jpg")
        img2 = img2.resize((550, 220), Image.NEAREST)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        f_lbl2 = Label(self.root, image=self.photoimg2)  # Use f_lbl2 for clarity
        f_lbl2.place(x=550, y=0, width=550, height=220)

        # Image 3
        img3 = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\student3.jpg")
        img3 = img3.resize((530, 220), Image.NEAREST)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        f_lbl3 = Label(self.root, image=self.photoimg3)  # Use f_lbl3 for clarity
        f_lbl3.place(x=1080, y=0, width=530, height=220)

        # Title
        title_label = Label(bg_img, text="Student Details", font=("Times New Roman", 40, "bold"), bg="white", fg="green")
        title_label.place(x=0, y=220, width=1600, height=60)

        # Main frame
        main_frame = Frame(bg_img, bd=2,bg="white")
        main_frame.place(x=0, y=280, width=1590, height=860)

        #left label frame
        left_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Student Details", font=("Times New Roman", 12, "bold"))
        left_frame.place(x=10, y=10, width=780, height=580)


        #left image
        img_l = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\studentleft.jpg")
        img_l = img_l.resize((770, 180), Image.NEAREST)
        self.photoimg_l = ImageTk.PhotoImage(img_l)

        f_lbl_l = Label(left_frame, image=self.photoimg_l)  # Use f_lbl3 for clarity
        f_lbl_l.place(x=0, y=0, width=770, height=180)

        #current course frame
        current_course = LabelFrame(left_frame, bd=2, bg="white", relief=RIDGE, text="Current course Details", font=("Times New Roman", 12, "bold"))
        current_course.place(x=10, y=180, width=760, height=150)


        #department
        dept_label=Label(current_course,text="Department",font=("Times New Roman", 12, "bold"),bg="white")
        dept_label.grid(row=0,column=2)
        
        dept_combo=ttk.Combobox(current_course,textvariable=self.var_dept,font=("Times New Roman", 12, "bold"),width=30,state="readonly")
        dept_combo["values"]=("Select Department","CSE","ECE","EE","ME")
        dept_combo.current(0)
        dept_combo.grid(row=0,column=3,padx=10,pady=5,sticky=W)

        #course
        course_label=Label(current_course,text="Course",font=("Times New Roman", 12, "bold"),bg="white")
        course_label.grid(row=0,column=0)
        
        course_combo=ttk.Combobox(current_course,textvariable=self.var_course,font=("Times New Roman", 12, "bold"),width=30,state="readonly")
        course_combo["values"]=("Select Course","B.TECH","BE","B.SC")
        course_combo.current(0)
        course_combo.grid(row=0,column=1,padx=10,pady=5,sticky=W)



        #year
        year_label=Label(current_course,text="Year",font=("Times New Roman", 12, "bold"),bg="white")
        year_label.grid(row=1,column=0)
        
        year_combo=ttk.Combobox(current_course,textvariable=self.var_year,font=("Times New Roman", 12, "bold"),width=30,state="readonly")
        year_combo["values"]=("Select Year","1st","2nd","3rd","4th")
        year_combo.current(0)
        year_combo.grid(row=1,column=1,padx=10,pady=5,sticky=W)

        #sem
        sem_label=Label(current_course,text="Semester",font=("Times New Roman", 12, "bold"),bg="white")
        sem_label.grid(row=1,column=2)
        
        sem_combo=ttk.Combobox(current_course,textvariable=self.var_sem,font=("Times New Roman", 12, "bold"),width=30,state="readonly")
        sem_combo["values"]=("Select Sem","odd","even")
        sem_combo.current(0)
        sem_combo.grid(row=1,column=3,padx=10,pady=5,sticky=W)


        #class student info
        class_info = LabelFrame(left_frame, bd=2, bg="white", relief=RIDGE, text="Class Student Information", font=("Times New Roman", 12, "bold"))
        class_info.place(x=10, y=330, width=760, height=220)
        #STUDENT ID
        sid_label=Label(class_info, text="Student Id", font=("Times New Roman", 12, "bold"),bg="white")
        sid_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

        sid_entry=ttk.Entry(class_info,textvariable=self.var_std_id,width=30,font=("Times New Roman", 12, "bold"))
        sid_entry.grid(row=0,column=1,padx=10,pady=5,sticky=W)

        #Student Name
        sn_label=Label(class_info, text="Student Name", font=("Times New Roman", 12, "bold"),bg="white")
        sn_label.grid(row=0,column=2,padx=10,pady=5,sticky=W)

        sn_entry=ttk.Entry(class_info,textvariable=self.var_name,width=30,font=("Times New Roman", 12, "bold"))
        sn_entry.grid(row=0,column=3,padx=10,pady=5,sticky=W)

        #section
        sec_label=Label(class_info, text="Section", font=("Times New Roman", 12, "bold"),bg="white")
        sec_label.grid(row=1,column=0,padx=10,pady=5,sticky=W)

        sec_entry=ttk.Entry(class_info,textvariable=self.var_sec,width=30,font=("Times New Roman", 12, "bold"))
        sec_entry.grid(row=1,column=1,padx=10,pady=5,sticky=W)

        #Roll No
        roll_label=Label(class_info, text="Roll No", font=("Times New Roman", 12, "bold"),bg="white")
        roll_label.grid(row=1,column=2,padx=10,pady=5,sticky=W)

        roll_entry=ttk.Entry(class_info,textvariable=self.var_roll_no,width=30,font=("Times New Roman", 12, "bold"))
        roll_entry.grid(row=1,column=3,padx=10,pady=5,sticky=W)

        #gender
        gen_label=Label(class_info, text="Gender", font=("Times New Roman", 12, "bold"),bg="white")
        gen_label.grid(row=2,column=0,padx=10,pady=5,sticky=W)

        #gen_entry=ttk.Entry(class_info,textvariable=self.var_gender,width=30,font=("Times New Roman", 12, "bold"))
        #gen_entry.grid(row=2,column=1,padx=10,pady=5,sticky=W)

        gender_combo=ttk.Combobox(class_info,textvariable=self.var_gender,font=("Times New Roman", 12, "bold"),width=28,state="readonly")
        gender_combo["values"]=("Select Gender","Male","Female","Other")
        gender_combo.current(0)
        gender_combo.grid(row=2,column=1,padx=10,pady=5,sticky=W)

        #Email
        email_label=Label(class_info, text="Email", font=("Times New Roman", 12, "bold"),bg="white")
        email_label.grid(row=2,column=2,padx=10,pady=5,sticky=W)

        email_entry=ttk.Entry(class_info,textvariable=self.var_mail,width=30,font=("Times New Roman", 12, "bold"))
        email_entry.grid(row=2,column=3,padx=10,pady=5,sticky=W)

        style = ttk.Style()
        style.configure("TRadiobutton", background="white") 

        #radio button
        self.var_radio1 = StringVar()
        radbttn1 = ttk.Radiobutton(class_info, variable=self.var_radio1, text="Take Photo Sample", value="Yes")
        radbttn1.grid(row=3, column=0)
        

        
        radbttn2 = ttk.Radiobutton(class_info,variable=self.var_radio1, text="No Photo Sample", value="No")
        radbttn2.grid(row=3, column=2)
        

        #button Frame
        bttn_frame = LabelFrame(class_info, bd=2, bg="white", relief=RIDGE)
        bttn_frame.place(x=5, y=130, width=720, height=30)

        save_bttn=Button(bttn_frame,text="Save",command=self.add_data,width=18,font=("Times New Roman", 12, "bold"),bg="green",fg="white")
        save_bttn.grid(row=0,column=0,padx=4)

        upd_bttn=Button(bttn_frame,text="Update",command=self.update_data,width=18,font=("Times New Roman", 12, "bold"),bg="blue",fg="white")
        upd_bttn.grid(row=0,column=1,padx=4)

        del_bttn=Button(bttn_frame,text="Delete",command=self.delete_data,width=18,font=("Times New Roman", 12, "bold"),bg="red",fg="white")
        del_bttn.grid(row=0,column=2,padx=4)

        res_bttn=Button(bttn_frame,text="Reset",command=self.reset_data,width=18,font=("Times New Roman", 12, "bold"),bg="red",fg="white")
        res_bttn.grid(row=0,column=3,padx=4)
        #button frame for take and update
        bttn_frame1 = LabelFrame(class_info, bd=2, bg="white", relief=RIDGE)
        bttn_frame1.place(x=5, y=160, width=720, height=40)
        #take pic button in frame 2
        take_pic_bttn=Button(bttn_frame1,command=self.generate_dataset,text="Take Picture",width=38,font=("Times New Roman", 12, "bold"),bg="green",fg="white")
        take_pic_bttn.grid(row=0,column=0,padx=200)

        #left frame complete


        #right label frame
        right_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Student Details", font=("Times New Roman", 12, "bold"))
        right_frame.place(x=750, y=10, width=780, height=580)


        img_r = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\studentright.jpg")
        img_r = img_r.resize((770, 180), Image.NEAREST)
        self.photoimg_r = ImageTk.PhotoImage(img_r)

        f_lbl_r = Label(right_frame, image=self.photoimg_r)  # Use f_lbl3 for clarity
        f_lbl_r.place(x=0, y=0, width=780, height=180)





        #table frame
        table_frame = LabelFrame(right_frame, bd=2, bg="white", relief=RIDGE, text="Table", font=("Times New Roman", 12, "bold"))
        table_frame.place(x=10, y=260, width=760, height=280)

        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

        self.student_table=ttk.Treeview(table_frame,column=("dept","course","year","sem","Student Id","Name","Roll No","Sec","Email","gender","Photo"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        self.student_table.heading("dept",text="Department")
        self.student_table.heading("course",text="Course")
        self.student_table.heading("year",text="Year")
        self.student_table.heading("sem",text="Semester")
        self.student_table.heading("Student Id",text="Student Id")
        self.student_table.heading("Name",text="Name")
        self.student_table.heading("Roll No",text="Roll NO")
        self.student_table.heading("Sec",text="Section")
        self.student_table.heading("Email",text="Email Addr")
        self.student_table.heading("gender",text="Gender")
        self.student_table.heading("Photo",text="Photo")
        self.student_table["show"]="headings"
        self.student_table.column("dept",width=80)
        self.student_table.column("course",width=80)
        self.student_table.column("year",width=80)
        self.student_table.column("sem",width=80)
        self.student_table.column("Student Id",width=80)
        self.student_table.column("Name",width=80)
        self.student_table.column("Roll No",width=80)
        self.student_table.column("Sec",width=80)
        self.student_table.column("Email",width=80)
        self.student_table.column("gender",width=80)
        self.student_table.column("Photo",width=80)







        self.student_table.pack(fill=BOTH,expand=1)
        self.fetch_data()
        self.student_table.bind("<ButtonRelease>",self.get_cursor)

    # ============== Function dec ============================

    def add_data(self):
        if self.var_dept.get()=="Select Department" or self.var_course=="Select Course" or self.var_year=="Select Year" or self.var_sem=="Select Sem" or self.var_name.get()==""or self.var_std_id.get()=="":
            messagebox.showerror("error","all fields are required",parent=self.root)
        else:
            try:
                conn=mysql.connector.connect(host='localhost',username='root',password='Pk2005',database='face_recognition')
                my_cursor=conn.cursor()
                my_cursor.execute("Insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(
                                                                                        self.var_dept.get(),
                                                                                        self.var_course.get(),
                                                                                        self.var_year.get(),
                                                                                        self.var_sem.get(),
                                                                                        self.var_std_id.get(),
                                                                                        self.var_name.get(),
                                                                                        self.var_roll_no.get(),
                                                                                        self.var_sec.get(),
                                                                                        self.var_mail.get(),
                                                                                        self.var_gender.get(),
                                                                                        self.var_radio1.get()
                                                                                    ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("success","added successfully",parent=self.root)
            except Exception as es:
                messagebox.showerror("error",f"Due to : {str(es)}",parent=self.root)

    #============================================fetch data=====================================================
    def fetch_data(self):
        conn=mysql.connector.connect(host='localhost',username='root',password='Pk2005',database='face_recognition')
        my_cursor=conn.cursor()
        my_cursor.execute("Select * from student")
        data=my_cursor.fetchall()

        if len(data)!=0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("",END,values=i)
            conn.commit()
        conn.close()
    
    #====================get Function============================
    def get_cursor(self,event=""):
        cursor_focus=self.student_table.focus()
        content=self.student_table.item(cursor_focus)
        data=content["values"]

        self.var_dept.set(data[0]),
        self.var_course.set(data[1]),
        self.var_year.set(data[2]),
        self.var_sem.set(data[3]),
        self.var_std_id.set(data[4]),
        self.var_name.set(data[5]),
        self.var_roll_no.set(data[6]),
        self.var_sec.set(data[7]),
        self.var_mail.set(data[8]),
        self.var_gender.set(data[9]),
        self.var_radio1.set(data[10])
    

    #============================Update function=========
    def update_data(self):
        if self.var_dept.get()=="Select Department" or self.var_course=="Select Course" or self.var_year=="Select Year" or self.var_sem=="Select Sem" or self.var_gender.get()=="Select Gender" or self.var_name.get()=="" or self.var_std_id.get()=="":
            messagebox.showerror("error","all fields are required",parent=self.root)
        else:
            try:
                Update=messagebox.askyesno("Update","Do you want to update student details",parent=self.root)
                if Update>0:
                    conn=mysql.connector.connect(host='localhost',username='root',password='Pk2005',database='face_recognition')
                    my_cursor=conn.cursor()
                    my_cursor.execute("Update student Set Dept=%s,Cousre=%s,Year=%s,Sem=%s,Name=%s,RollNo =%s,Section=%s,Email_Address=%s,Gender=%s,PhotoSample=%s where Student_Id=%s",(
                        self.var_dept.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_sem.get(),
                        self.var_name.get(),
                        self.var_roll_no.get(),
                        self.var_sec.get(),
                        self.var_mail.get(),
                        self.var_gender.get(),  
                        self.var_radio1.get(),
                        self.var_std_id.get()
                    ))
                    messagebox.showinfo("Success","Student details successfully updated",parent=self.root)
                    conn.commit()
                    self.fetch_data()
                conn.close()
            except Exception as es:
                messagebox.showerror("Error",f"Due to:{str(es)}",parent=self.root)


    #===================delete function===========================
    def delete_data(self):
        if self.var_std_id.get()=="":
            messagebox.showerror("error","Student id is required",parent=self.root)
        else:
            try:
                Delete=messagebox.askyesno("Student Delete Page","Do you want to delete the data",parent=self.root)
                if Delete>0:
                    conn=mysql.connector.connect(host='localhost',username='root',password='Pk2005',database='face_recognition')
                    my_cursor=conn.cursor()
                    sql="delete from student where Student_Id=%s"
                    val=(self.var_std_id.get(),)
                    my_cursor.execute(sql,val)
                else:
                    if not delete:
                        return 
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Delete ","Student details successfully deleted",parent=self.root)
            except Exception as es:
                messagebox.showerror("Error",f"Due to:{str(es)}",parent=self.root)

    #================Reset Function=================================
    def reset_data(self):
        self.var_dept.set("Select Department") 
        self.var_course.set("Select Course") 
        self.var_year.set("Select Year" )
        self.var_sem.set("Select Sem") 
        self.var_gender.set("Select Gender")
        self.var_name.set("") 
        self.var_std_id.set("")
        self.var_roll_no.set("")
        self.var_sec.set("")
        self.var_mail.set("")
        self.var_radio1.set("")



    #========== Take photo sample =============
    def generate_dataset(self):
        if (
            self.var_dept.get() == "Select Department" or
            self.var_course.get() == "Select Course" or
            self.var_year.get() == "Select Year" or
            self.var_sem.get() == "Select Sem" or
            self.var_gender.get() == "Select Gender" or
            self.var_name.get() == "" or
            self.var_std_id.get() == ""
        ):
            messagebox.showerror("Error", "All fields are required", parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(
                    host="localhost",
                    username="root",
                    password="Pk2005",
                    database="face_recognition"
                )
                my_cursor = conn.cursor()
                my_cursor.execute("SELECT * FROM student")
                myresult = my_cursor.fetchall()
                id=0
                for x in myresult:
                    id+=1

                

                my_cursor.execute("""
                    UPDATE student
                    SET Dept=%s, Cousre=%s, Year=%s, Sem=%s, Name=%s, RollNo=%s, Section=%s, Email_Address=%s, Gender=%s, PhotoSample=%s
                    WHERE Student_Id=%s
                """, (
                    self.var_dept.get(),
                    self.var_course.get(),
                    self.var_year.get(),
                    self.var_sem.get(),
                    self.var_name.get(),
                    self.var_roll_no.get(),
                    self.var_sec.get(),
                    self.var_mail.get(),
                    self.var_gender.get(),
                    self.var_radio1.get(),
                    self.var_std_id.get()==id+1
                ))
                conn.commit()
                self.fetch_data()
                self.reset_data()
                conn.close()

                # Load pre-defined data on face detection
                face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

                def face_cropped(img):
                    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                    faces = face_classifier.detectMultiScale(gray, 1.3, 5)
                    for (x, y, w, h) in faces:
                        face_cropped = img[y:y + h, x:x + w]
                        return face_cropped
                    return None

                cap = cv2.VideoCapture(0)
                img_id = 0

                while True:
                    ret, my_frame = cap.read()
                    if not ret:
                        break

                    cropped_face = face_cropped(my_frame)
                    if cropped_face is not None:
                        img_id += 1
                        face = cv2.resize(cropped_face, (450, 450))
                        face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                        file_name_path = f"Data/user.{id}.{img_id}.jpg"
                        cv2.imwrite(file_name_path, face)
                        cv2.putText(face, str(img_id), (50, 50), cv2.FONT_HERSHEY_COMPLEX, 2, (0, 255, 0), 2)
                        cv2.imshow("Cropped Face", face)

                    if cv2.waitKey(1) == 13 or int(img_id) == 100:  # Enter key or 100 images
                        break
                cap.release()
                cv2.destroyAllWindows()
                messagebox.showinfo("Result", "Dataset creation completed", parent=self.root)

            except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = Student(root)
    root.mainloop()
