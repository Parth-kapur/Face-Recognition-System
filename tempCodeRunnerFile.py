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
