from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
from datetime import datetime
import cv2, pickle, face_recognition
import numpy as np


class Face_recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1600x900+0+0")
        self.root.title("Face Recognition System")
        title_label = Label(self.root, text="Face Detection (CNN Based)", font=("Times New Roman", 40, "bold"),
                            bg="white", fg="red")
        title_label.place(x=0, y=20, width=1600, height=60)

        # left image
        img_L = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\detect.jpg")
        img_L = img_L.resize((800, 820), Image.NEAREST)
        self.photoimg_L = ImageTk.PhotoImage(img_L)
        f_lbl = Label(self.root, image=self.photoimg_L)
        f_lbl.place(x=0, y=80, width=800, height=820)

        # right image
        img_R = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\Detect2.png")
        img_R = img_R.resize((800, 820), Image.NEAREST)
        self.photoimg_R = ImageTk.PhotoImage(img_R)
        f_lbl2 = Label(self.root, image=self.photoimg_R)
        f_lbl2.place(x=800, y=80, width=800, height=820)

        bt_1 = Button(f_lbl2, text="Face Recognition", command=self.face_recog,
                      cursor="hand2", font=("times new roman", 15, "bold"),
                      bg="green", fg="Yellow")
        bt_1.place(x=300, y=750, width=200, height=60)

    # ==================== Attendance =======================
    def mark_attendance(self, i, r, n, d):
        with open("attendance.csv", "a+", newline="\n") as f:
            f.seek(0)
            mydatalist = f.readlines()
            name_list = []
            last_entry_date = {}

            for line in mydatalist:
                entry = line.strip().split(",")
                if len(entry) >= 6:
                    pid = entry[0]
                    date = entry[5]
                    name_list.append(pid)
                    last_entry_date[pid] = date

            now = datetime.now()
            d1 = now.strftime("%d/%m/%Y")
            dtstring = now.strftime("%H:%M:%S")

            if i not in name_list or (i in name_list and last_entry_date.get(i) != d1):
                f.writelines(f"\n{i},{r},{n},{d},{dtstring},{d1},Present")

    # ==================== Face Recognition =======================
    def face_recog(self):
        try:
            # Load embeddings from training
            with open("encodings.pkl", "rb") as f:
                data = pickle.load(f)
        except FileNotFoundError:
            messagebox.showerror("Error", "Encodings file not found. Please train the data first.", parent=self.root)
            return

        tolerance = 0.45  # strict threshold

        video_cap = cv2.VideoCapture(0)
        while True:
            ret, frame = video_cap.read()
            if not ret:
                print("Failed to capture frame. Check your camera.")
                break

            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            boxes = face_recognition.face_locations(rgb)
            encodings = face_recognition.face_encodings(rgb, boxes)

            for encoding, box in zip(encodings, boxes):
                distances = face_recognition.face_distance(data["encodings"], encoding)
                best_match_index = np.argmin(distances) if len(distances) > 0 else None

                name = "Unknown"
                i, r, n, d = "0", "Unknown", "Unknown", "Unknown"

                if best_match_index is not None and distances[best_match_index] < tolerance:
                    id = data["ids"][best_match_index]

                    # Fetch student info from MySQL
                    conn = mysql.connector.connect(host='localhost', username='root',
                                                   password='Pk2005', database='face_recognition')
                    my_cursor = conn.cursor()

                    my_cursor.execute("select Name from student where Student_Id=%s", (id,))
                    n = my_cursor.fetchone()
                    n = "+".join(n) if n else "Unknown"

                    my_cursor.execute("select RollNo from student where Student_Id=%s", (id,))
                    r = my_cursor.fetchone()
                    r = "+".join(r) if r else "Unknown"

                    my_cursor.execute("select Dept from student where Student_Id=%s", (id,))
                    d = my_cursor.fetchone()
                    d = "+".join(d) if d else "Unknown"

                    my_cursor.execute("select Student_Id from student where Student_Id=%s", (id,))
                    i = my_cursor.fetchone()
                    i = "+".join(i) if i else "Unknown"

                    conn.close()

                    name = f"{n} ({i})"
                    self.mark_attendance(i, r, n, d)

                (top, right, bottom, left) = box
                cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
                cv2.putText(frame, name, (left, top - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

                # 🔹 Show distance score for debugging
                if best_match_index is not None:
                    score_text = f"Dist: {distances[best_match_index]:.2f}"
                    cv2.putText(frame, score_text, (left, bottom + 20),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)

            cv2.imshow("Face Recognition (CNN)", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):  # press 'q' to quit
                break

        video_cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    root = Tk()
    obj = Face_recognition(root)
    root.mainloop()
