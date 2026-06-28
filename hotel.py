from tkinter import *   # powerful GUI interface
from PIL import Image, ImageTk   # pip install pillow
from customer import Cust_Win

class HotelManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Hotel Management System")
        self.root.geometry("1550x800+0+0")

        # *************** Top Welcome Label ***************
        label = Label(self.root, text="Welcome to Hotel Management System",
                      font=("Arial", 20))
        label.pack(pady=20)

        # *************** Nav Image ***************
        img1 = Image.open(r"C:\Users\shreya\OneDrive\Desktop\HotelMangementSystem\image\nav.png")
        img1 = img1.resize((1350, 150), Image.Resampling.LANCZOS)
        self.photoimg_nav = ImageTk.PhotoImage(img1)

        labimg = Label(self.root, image=self.photoimg_nav, bd=4, relief=RIDGE)
        labimg.place(x=230, y=0, width=1350, height=150)

        # *************** Logo Image with Black BG ***************
        img2 = Image.open(r"C:\Users\shreya\OneDrive\Desktop\HotelMangementSystem\image\logo.png")
        img2 = img2.resize((230, 140), Image.Resampling.LANCZOS)

        # Convert white background to transparent
        img2 = img2.convert("RGBA")
        datas = img2.getdata()
        newData = []
        for item in datas:
            if item[0] > 200 and item[1] > 200 and item[2] > 200:
                newData.append((0, 0, 0, 0))  # transparent
            else:
                newData.append(item)
        img2.putdata(newData)

        # Create black background and paste logo
        bg = Image.new("RGB", (230, 150), "black")
        bg.paste(img2, (0, 0), img2)
        self.photoimg2 = ImageTk.PhotoImage(bg)

        lab_logo = Label(self.root, image=self.photoimg2, bd=4, relief=RIDGE, bg="black")
        lab_logo.place(x=0, y=0, width=230, height=150)

        # *************** Title Label ***************
        lab_title = Label(self.root, text="Welcome to Hotel Management System",
                          font=("times new roman", 40), bg="black", fg="gold",
                          bd=2, relief=RIDGE)
        lab_title.place(x=0, y=150, width=1550, height=50)

        # *************** Main Frame ***************
        main_frame = Frame(self.root, bd=4, relief=RIDGE)
        main_frame.place(x=0, y=200, width=1550, height=600)

        # *************** Menu Label ***************
        lab_Menu = Label(main_frame, text="MENU",
                         font=("times new roman", 20), bg="black", fg="gold",
                         bd=2, relief=RIDGE)
        lab_Menu.place(x=0, y=0, width=300)

        # *************** Button Frame ***************
        btn_frame = Frame(main_frame, bd=4, relief=RIDGE)
        btn_frame.place(x=0, y=35, width=228, height=190)

        cust_btn = Button(btn_frame, text="CUSTOMER", command=self.cust_details,
                          width=22, font=("times new roman", 14),
                          bg="black", fg="gold", bd=0, cursor="hand1", relief=RIDGE)
        cust_btn.grid(row=0, column=0, pady=1)

        room_btn = Button(btn_frame, text="ROOMS",
                          width=22, font=("times new roman", 14),
                          bg="black", fg="gold", bd=0, cursor="hand1", relief=RIDGE)
        room_btn.grid(row=1, column=0, pady=1)

        details_btn = Button(btn_frame, text="DETAILS",
                             width=22, font=("times new roman", 14),
                             bg="black", fg="gold", bd=0, cursor="hand1", relief=RIDGE)
        details_btn.grid(row=2, column=0, pady=1)

        report_btn = Button(btn_frame, text="REPORT",
                            width=22, font=("times new roman", 14),
                            bg="black", fg="gold", bd=0, cursor="hand1", relief=RIDGE)
        report_btn.grid(row=3, column=0, pady=1)

        logout_btn = Button(btn_frame, text="LOG-OUT",
                            width=22, font=("times new roman", 14),
                            bg="black", fg="gold", bd=0, cursor="hand1", relief=RIDGE)
        logout_btn.grid(row=4, column=0, pady=1)

        # *************** Left Side Image ***************
        img3 = Image.open(r"C:\Users\shreya\OneDrive\Desktop\HotelMangementSystem\image\home.png")
        img3 = img3.resize((1310, 590), Image.Resampling.LANCZOS)
        self.photoimg_home = ImageTk.PhotoImage(img3)

        labimg3 = Label(main_frame, image=self.photoimg_home, bd=4, relief=RIDGE)
        labimg3.place(x=225, y=0, width=1310, height=580)

        # *************** Down Images ***************
        img4 = Image.open(r"C:\Users\shreya\OneDrive\Desktop\HotelMangementSystem\image\righthome (1).png")
        img4 = img4.resize((220, 210), Image.Resampling.LANCZOS)
        self.photoimg_righthome = ImageTk.PhotoImage(img4)


        labimg4 = Label(main_frame, image=self.photoimg_righthome, bd=4, relief=RIDGE)
        labimg4.place(x=0, y=220, width=230, height=210)

        img5 = Image.open(r"C:\Users\shreya\OneDrive\Desktop\HotelMangementSystem\image\righthome2.png")
        img5 = img5.resize((430, 210), Image.Resampling.LANCZOS)
        self.photoimg_righthome2 = ImageTk.PhotoImage(img5)

        labimg5 = Label(main_frame, image=self.photoimg_righthome2, bd=4, relief=RIDGE)
        labimg5.place(x=0, y=430, width=230, height=185)

    # *************** Customer Page Function ***************
    def cust_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Cust_Win(self.new_window)


if __name__ == "__main__":
    root = Tk()
    app = HotelManagementSystem(root)
    root.mainloop()
