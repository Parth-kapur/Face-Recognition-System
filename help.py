from tkinter import *
from tkinter import ttk


class HelpDesk:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1600x900+0+0")
        self.root.title("Help Desk")
        #title
        title_lbl = Label(self.root, text="Help Desk", font=("times new roman", 40, "bold"), bg="white", fg="red")
        title_lbl.place(x=0, y=0, width=1600, height=70)

        #contact frame
        contact_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        contact_frame.place(x=100, y=100, width=1400, height=700)

        #contact title
        contact_title = Label(contact_frame, text="Contact Information", font=("times new roman", 30, "bold"), bg="white", fg="blue")
        contact_title.place(x=0, y=10, width=600)


        contact_lbl1 = Label(contact_frame, text="Phone: +123 456 7890", font=("times new roman", 20, "bold"), bg="white", fg="black")
        contact_lbl1.place(x=50, y=100)

        contact_lbl2 = Label(contact_frame, text="Email: support@facerecognition.com", font=("times new roman", 20, "bold"), bg="white", fg="black")
        contact_lbl2.place(x=50, y=160)

        contact_lbl3 = Label(contact_frame, text="Address: 123, Tech Park, Dehradun , India", font=("times new roman", 20, "bold"), bg="white", fg="black")
        contact_lbl3.place(x=50, y=220)


if __name__ == "__main__":
    root = Tk()
    obj = HelpDesk(root)
    root.mainloop()
