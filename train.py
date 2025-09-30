from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import os, pickle
import face_recognition


class Train:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1600x900+0+0")
        self.root.title("Face Recognition System")

        title_label = Label(self.root, text="Train DataSet (CNN Based)", font=("Times New Roman", 40, "bold"),
                            bg="white", fg="red")
        title_label.place(x=0, y=20, width=1600, height=60)

        # top image
        img_top = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\train.jpg")
        img_top = img_top.resize((1600, 370), Image.NEAREST)
        self.photoimg_top = ImageTk.PhotoImage(img_top)
        f_lbl = Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=0, y=80, width=1600, height=370)

        # train button
        bt_1 = Button(self.root, text="TRAIN DATA", command=self.train_classifier, cursor="hand2",
                      font=("times new roman", 15, "bold"), bg="blue", fg="Yellow")
        bt_1.place(x=0, y=450, width=1600, height=60)

        # lower image
        img_bt = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\train2.png")
        img_bt = img_bt.resize((1600, 390), Image.NEAREST)
        self.photoimg_bt = ImageTk.PhotoImage(img_bt)
        f_lbl1 = Label(self.root, image=self.photoimg_bt)
        f_lbl1.place(x=0, y=500, width=1600, height=390)

    def train_classifier(self):
        try:
            data_dir = "Data"
            known_encodings = []
            known_ids = []

            files = [f for f in os.listdir(data_dir) if f.endswith((".jpg", ".png"))]

            if not files:
                messagebox.showerror("Error", "No images found in Data folder!", parent=self.root)
                return

            for idx, file in enumerate(files):
                path = os.path.join(data_dir, file)
                img = face_recognition.load_image_file(path)
                encodings = face_recognition.face_encodings(img)

                if len(encodings) > 0:
                    encoding = encodings[0]
                    # Your files are like user.<id>.<num>.jpg
                    try:
                        id = int(file.split(".")[1])
                    except:
                        id = 0  # fallback if filename format is wrong
                    known_encodings.append(encoding)
                    known_ids.append(id)

                # ✅ Progress message in console instead of GUI freeze
                print(f"[INFO] Processed {idx + 1}/{len(files)} images")

            # Save encodings + IDs
            with open("encodings.pkl", "wb") as f:
                pickle.dump({"encodings": known_encodings, "ids": known_ids}, f)

            messagebox.showinfo("Result", "Training dataset completed and encodings saved!", parent=self.root)

        except Exception as e:
            messagebox.showerror("Error", f"Error occurred: {e}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()
