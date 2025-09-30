from tkinter import *
from PIL import Image, ImageTk


class Developer:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1600x900+0+0")
        self.root.title("Developer")

        #background image
        bg_img = Image.open(r"C:\Users\parth\Desktop\Face Recognition\GUI\dvelop.jpg")
        bg_img = bg_img.resize((1600, 900), Image.NEAREST)
        self.photo_bg = ImageTk.PhotoImage(bg_img)

        bg_label = Label(self.root, image=self.photo_bg)
        bg_label.place(x=0, y=0, width=1600, height=900)

        #title
        title_lbl = Label(self.root, text="Developer", font=("times new roman", 40, "bold"), bg="white", fg="red")
        title_lbl.place(x=0, y=0, width=1600, height=70)

        #developer image
        dev_img = Image.open(r"C:\Users\parth\Pictures\iPhone backup\IMG_4473.JPG")
        dev_img = dev_img.rotate(-90, expand=True)
        dev_img = dev_img.resize((200, 200), Image.NEAREST)
        self.photo_dev = ImageTk.PhotoImage(dev_img)

        dev_label = Label(self.root, image=self.photo_dev, bg="white")
        dev_label.place(x=700, y=200, width=200, height=200)

        #developer name
        name_lbl = Label(self.root, text="Parth kapur", font=("times new roman", 30, "bold"), bg="white", fg="blue")
        name_lbl.place(x=650, y=450, width=300, height=50)


if __name__ == "__main__":
    root = Tk()
    obj = Developer(root)
    root.mainloop()
