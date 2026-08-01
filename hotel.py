import os
from tkinter import *
from tkinter import messagebox


from PIL import Image, ImageTk   # pip install pillow
from customer import Cust_Win
from room import RoomBooking

class HotelManagementSystem:

    def __init__(self, root):
        self.root = root
        self.root.title("Hotel Management System")
        self.root.geometry("1550x800+0+0")
        self.root.configure(bg="#1E1E1E")

        # Base path for images
        base_dir = os.path.dirname(os.path.abspath(__file__))
        img_dir = os.path.join(base_dir, "image")

        # *************** Top Welcome Label ***************
        label = Label(self.root, text="Welcome to Hotel Management System",
                      font=("Arial", 20, "bold"), bg="#1E1E1E", fg="#FFD700")
        label.pack(pady=20)

        # *************** Nav Image ***************
        nav_path = os.path.join(img_dir, "nav.png")
        if os.path.exists(nav_path):
            img1 = Image.open(nav_path)
            img1 = img1.resize((1350, 150), Image.Resampling.LANCZOS)
            self.photoimg_nav = ImageTk.PhotoImage(img1)
            labimg = Label(self.root, image=self.photoimg_nav, bd=4, relief=RIDGE, bg="#1E1E1E")
            labimg.place(x=230, y=0, width=1350, height=150)

        # *************** Logo Image with Dark Grey BG ***************
        logo_path = os.path.join(img_dir, "logo.png")
        if os.path.exists(logo_path):
            img2 = Image.open(logo_path)
            img2 = img2.resize((230, 140), Image.Resampling.LANCZOS)
            img2 = img2.convert("RGBA")
            datas = img2.getdata()
            newData = []
            for item in datas:
                if item[0] > 200 and item[1] > 200 and item[2] > 200:
                    newData.append((0, 0, 0, 0))  # transparent
                else:
                    newData.append(item)
            img2.putdata(newData)

            bg = Image.new("RGBA", (230, 150), "#1E1E1E")
            bg.paste(img2, (0, 0), img2)
            self.photoimg2 = ImageTk.PhotoImage(bg)

            lab_logo = Label(self.root, image=self.photoimg2, bd=4, relief=RIDGE, bg="#1E1E1E")
            lab_logo.place(x=0, y=0, width=230, height=150)

        # *************** Title Label ***************
        lab_title = Label(self.root, text="Welcome to Hotel Management System",
                          font=("times new roman", 40, "bold"), bg="#1E1E1E", fg="#FFD700",
                          bd=2, relief=RIDGE)
        lab_title.place(x=0, y=150, width=1550, height=50)

        # *************** Main Frame ***************
        main_frame = Frame(self.root, bd=4, relief=RIDGE, bg="#1E1E1E")
        main_frame.place(x=0, y=200, width=1550, height=600)

        # *************** Menu Label ***************
        lab_Menu = Label(main_frame, text="MENU",
                         font=("times new roman", 20, "bold"), bg="#1E1E1E", fg="#FFD700",
                         bd=2, relief=RIDGE)
        lab_Menu.place(x=0, y=0, width=228)

        # *************** Button Frame ***************
        btn_frame = Frame(main_frame, bd=4, relief=RIDGE, bg="#1E1E1E")
        btn_frame.place(x=0, y=35, width=228, height=190)

        # Helper method for styled buttons with hover effect
        def create_themed_button(parent, text, command=None):
            btn = Button(parent, text=text, command=command,
                         width=22, font=("times new roman", 14, "bold"),
                         bg="#FFD700", fg="black", bd=1, cursor="hand1",
                         activebackground="#FFA500", activeforeground="white",
                         relief=RIDGE)
            btn.bind("<Enter>", lambda e: btn.config(bg="#FFA500", fg="white"))
            btn.bind("<Leave>", lambda e: btn.config(bg="#FFD700", fg="black"))
            return btn

        cust_btn = create_themed_button(btn_frame, "CUSTOMER", self.cust_details)
        cust_btn.grid(row=0, column=0, pady=1)

        room_btn = create_themed_button(btn_frame, "ROOMS", self.room_details)
        room_btn.grid(row=1, column=0, pady=1)

        details_btn = create_themed_button(btn_frame, "DETAILS", self.details_window)
        details_btn.grid(row=2, column=0, pady=1)

        report_btn = create_themed_button(btn_frame, "REPORT", self.report_window)
        report_btn.grid(row=3, column=0, pady=1)

        logout_btn = create_themed_button(btn_frame, "LOG-OUT", self.logout)
        logout_btn.grid(row=4, column=0, pady=1)

        # *************** Left Side Image ***************
        home_path = os.path.join(img_dir, "home.png")
        if os.path.exists(home_path):
            img3 = Image.open(home_path)
            img3 = img3.resize((1310, 590), Image.Resampling.LANCZOS)
            self.photoimg_home = ImageTk.PhotoImage(img3)
            labimg3 = Label(main_frame, image=self.photoimg_home, bd=4, relief=RIDGE, bg="#1E1E1E")
            labimg3.place(x=225, y=0, width=1310, height=580)

        # *************** Down Images ***************
        righthome1_path = os.path.join(img_dir, "righthome (1).png")
        if os.path.exists(righthome1_path):
            img4 = Image.open(righthome1_path)
            img4 = img4.resize((220, 210), Image.Resampling.LANCZOS)
            self.photoimg_righthome = ImageTk.PhotoImage(img4)
            labimg4 = Label(main_frame, image=self.photoimg_righthome, bd=4, relief=RIDGE, bg="#1E1E1E")
            labimg4.place(x=0, y=220, width=230, height=210)

        righthome2_path = os.path.join(img_dir, "righthome2.png")
        if os.path.exists(righthome2_path):
            img5 = Image.open(righthome2_path)
            img5 = img5.resize((430, 210), Image.Resampling.LANCZOS)
            self.photoimg_righthome2 = ImageTk.PhotoImage(img5)
            labimg5 = Label(main_frame, image=self.photoimg_righthome2, bd=4, relief=RIDGE, bg="#1E1E1E")
            labimg5.place(x=0, y=430, width=230, height=185)

    # *************** Action Functions ***************
    def cust_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Cust_Win(self.new_window)

    def room_details(self):
        self.new_window = Toplevel(self.root)
        self.app = RoomBooking(self.new_window)


    def details_window(self):
        self.new_window = Toplevel(self.root)
        self.app = Cust_Win(self.new_window)

    def report_window(self):
        messagebox.showinfo("Report", "Hotel Report & Analytics module active.", parent=self.root)

    def logout(self):
        m_logout = messagebox.askyesno("Logout", "Are you sure you want to log out?", parent=self.root)
        if m_logout:
            self.root.destroy()



if __name__ == "__main__":
    root = Tk()
    app = HotelManagementSystem(root)
    root.mainloop()

