import os
from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime

class RoomBooking:
    def __init__(self, root):
        self.root = root
        self.root.title("Hotel Management System - Room Booking")
        self.root.geometry("1295x550+230+235")
        self.root.configure(bg="#1E1E1E")

        # Base path for images
        base_dir = os.path.dirname(os.path.abspath(__file__))
        img_dir = os.path.join(base_dir, "image")

        # TTK Styling
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TEntry", fieldbackground="white", foreground="black", insertcolor="black")
        style.configure("TCombobox", fieldbackground="white", foreground="black", background="white", selectbackground="#FFA500", selectforeground="white")
        style.map("TCombobox", fieldbackground=[('readonly', 'white')], foreground=[('readonly', 'black')])
        style.configure("Treeview", background="#1E1E1E", foreground="#FFD700", fieldbackground="#1E1E1E", rowheight=25)
        style.configure("Treeview.Heading", background="#FFD700", foreground="black", font=("times new roman", 11, "bold"))
        style.map("Treeview", background=[('selected', '#FFA500')], foreground=[('selected', 'white')])

        ################################ Variables #############################
        self.var_contact = StringVar()
        self.var_check_in = StringVar()
        self.var_check_out = StringVar()
        self.var_room_type = StringVar()
        self.var_room_no = StringVar()
        self.var_meal = StringVar()
        self.var_no_of_days = StringVar()
        self.var_paid_tax = StringVar()
        self.var_sub_total = StringVar()
        self.var_total_cost = StringVar()

        self.var_search_by = StringVar()
        self.var_search_txt = StringVar()

        # Helper method for themed buttons with hover effect
        def create_themed_button(parent, text, command=None, width=9, font=("arial", 12, "bold")):
            btn = Button(parent, text=text, command=command,
                         width=width, font=font,
                         bg="#FFD700", fg="black", bd=1, cursor="hand1",
                         activebackground="#FFA500", activeforeground="white",
                         relief=RIDGE)
            btn.bind("<Enter>", lambda e: btn.config(bg="#FFA500", fg="white"))
            btn.bind("<Leave>", lambda e: btn.config(bg="#FFD700", fg="black"))
            return btn

        # ******************************* Title *******************************
        lab_title = Label(
            self.root,
            text="ROOM BOOKING DETAILS",
            font=("times new roman", 18, "bold"),
            bg="#1E1E1E",
            fg="#FFD700",
            bd=2,
            relief=RIDGE
        )
        lab_title.place(x=0, y=0, width=1295, height=50)

        # ******************************* Logo *******************************
        logo_path = os.path.join(img_dir, "logo.png")
        if os.path.exists(logo_path):
            img2 = Image.open(logo_path)
            img2 = img2.resize((230, 140), Image.Resampling.LANCZOS)
            img2 = img2.convert("RGBA")
            datas = img2.getdata()
            newData = []
            for item in datas:
                if item[0] > 200 and item[1] > 200 and item[2] > 200:
                    newData.append((0, 0, 0, 0))
                else:
                    newData.append(item)
            img2.putdata(newData)
            bg = Image.new("RGBA", (230, 140), "#1E1E1E")
            bg.paste(img2, (0, 0), img2)
            self.photoimg2 = ImageTk.PhotoImage(bg)
            lab_logo = Label(self.root, image=self.photoimg2, bd=4, relief=RIDGE, bg="#1E1E1E")
            lab_logo.place(x=0, y=0, width=230, height=52)

        # ************************** LabelFrame ******************************
        labelframeleft = LabelFrame(self.root, bd=2, relief=RIDGE, text="Room Booking Details",
                                    padx=2, font=("times new roman", 12, "bold"),
                                    bg="#1E1E1E", fg="#FFD700")    
        labelframeleft.place(x=5, y=50, width=425, height=490)

        # Contact Number (Row 0)
        lbl_cust_contact = Label(labelframeleft, text="Customer Mobile:", pady=4, padx=2,
                                 font=("times new roman", 12, "bold"), bg="#1E1E1E", fg="#FFD700")
        lbl_cust_contact.grid(row=0, column=0, sticky=W)

        entry_contact = ttk.Entry(labelframeleft, textvariable=self.var_contact, width=20,
                                  font=("times new roman", 13, "bold"))
        entry_contact.grid(row=0, column=1, sticky=W)

        btn_fetch = create_themed_button(labelframeleft, "Fetch", command=self.fetch_customer_data, width=7, font=("arial", 9, "bold"))
        btn_fetch.place(x=340, y=4)

        # Check-in Date (Row 1)
        lbl_check_in = Label(labelframeleft, text="Check-in Date:", pady=4, padx=2,
                             font=("times new roman", 12, "bold"), bg="#1E1E1E", fg="#FFD700")
        lbl_check_in.grid(row=1, column=0, sticky=W)

        entry_check_in = ttk.Entry(labelframeleft, textvariable=self.var_check_in, width=29,
                                   font=("times new roman", 13, "bold"))
        entry_check_in.grid(row=1, column=1)

        # Check-out Date (Row 2)
        lbl_check_out = Label(labelframeleft, text="Check-out Date:", pady=4, padx=2,
                              font=("times new roman", 12, "bold"), bg="#1E1E1E", fg="#FFD700")
        lbl_check_out.grid(row=2, column=0, sticky=W)

        entry_check_out = ttk.Entry(labelframeleft, textvariable=self.var_check_out, width=29,
                                    font=("times new roman", 13, "bold"))
        entry_check_out.grid(row=2, column=1)

        # Room Type Combobox (Row 3)
        lbl_room_type = Label(labelframeleft, text="Room Type:", pady=4, padx=2,
                               font=("times new roman", 12, "bold"), bg="#1E1E1E", fg="#FFD700")
        lbl_room_type.grid(row=3, column=0, sticky=W)
        combo_room_type = ttk.Combobox(labelframeleft, textvariable=self.var_room_type, width=27,
                                        font=("times new roman", 13, "bold"), state="readonly")
        combo_room_type["value"] = ("Single", "Double", "Luxury", "Suite")
        combo_room_type.current(0)
        combo_room_type.grid(row=3, column=1)

        # Room Available Combobox (Row 4)
        lbl_room_no = Label(labelframeleft, text="Room No:", pady=4, padx=2,
                            font=("times new roman", 12, "bold"), bg="#1E1E1E", fg="#FFD700")
        lbl_room_no.grid(row=4, column=0, sticky=W)
        combo_room_no = ttk.Combobox(labelframeleft, textvariable=self.var_room_no, width=27,
                                      font=("times new roman", 13, "bold"), state="readonly")
        combo_room_no["value"] = ("101", "102", "103", "201", "202", "203", "301", "302", "303")
        combo_room_no.current(0)
        combo_room_no.grid(row=4, column=1)

        # Meal Combobox (Row 5)
        lbl_meal = Label(labelframeleft, text="Meal Type:", pady=4, padx=2,
                         font=("times new roman", 12, "bold"), bg="#1E1E1E", fg="#FFD700")
        lbl_meal.grid(row=5, column=0, sticky=W)
        combo_meal = ttk.Combobox(labelframeleft, textvariable=self.var_meal, width=27,
                                  font=("times new roman", 13, "bold"), state="readonly")
        combo_meal["value"] = ("Breakfast", "Lunch", "Dinner", "All Inclusive")
        combo_meal.current(0)
        combo_meal.grid(row=5, column=1)

        # No of Days (Row 6)
        lbl_no_days = Label(labelframeleft, text="No of Days:", pady=4, padx=2,
                            font=("times new roman", 12, "bold"), bg="#1E1E1E", fg="#FFD700")
        lbl_no_days.grid(row=6, column=0, sticky=W)
        entry_no_days = ttk.Entry(labelframeleft, textvariable=self.var_no_of_days, width=29,
                                  font=("times new roman", 13, "bold"))
        entry_no_days.grid(row=6, column=1)

        # Paid Tax (Row 7)
        lbl_paid_tax = Label(labelframeleft, text="Paid Tax:", pady=4, padx=2,
                             font=("times new roman", 12, "bold"), bg="#1E1E1E", fg="#FFD700")
        lbl_paid_tax.grid(row=7, column=0, sticky=W)
        entry_paid_tax = ttk.Entry(labelframeleft, textvariable=self.var_paid_tax, width=29,
                                   font=("times new roman", 13, "bold"), state="readonly")
        entry_paid_tax.grid(row=7, column=1)

        # Sub Total (Row 8)
        lbl_sub_total = Label(labelframeleft, text="Sub Total:", pady=4, padx=2,
                              font=("times new roman", 12, "bold"), bg="#1E1E1E", fg="#FFD700")
        lbl_sub_total.grid(row=8, column=0, sticky=W)
        entry_sub_total = ttk.Entry(labelframeleft, textvariable=self.var_sub_total, width=29,
                                    font=("times new roman", 13, "bold"), state="readonly")
        entry_sub_total.grid(row=8, column=1)

        # Total Cost (Row 9)
        lbl_total_cost = Label(labelframeleft, text="Total Cost:", pady=4, padx=2,
                               font=("times new roman", 12, "bold"), bg="#1E1E1E", fg="#FFD700")
        lbl_total_cost.grid(row=9, column=0, sticky=W)
        entry_total_cost = ttk.Entry(labelframeleft, textvariable=self.var_total_cost, width=29,
                                     font=("times new roman", 13, "bold"), state="readonly")
        entry_total_cost.grid(row=9, column=1)

        # ************************** Bill & Action Frame *******************************************
        btn_bill = create_themed_button(labelframeleft, "Calculate Bill", command=self.total_calculator, width=15, font=("arial", 11, "bold"))
        btn_bill.place(x=240, y=365)

        btn_frame = Frame(labelframeleft, bd=2, relief=RIDGE, bg="#1E1E1E")
        btn_frame.place(x=0, y=415, width=412, height=40)

        btn_Add = create_themed_button(btn_frame, "Add", command=self.add_data)   
        btn_Add.grid(row=0, column=0, padx=1)

        btn_Update = create_themed_button(btn_frame, "Update", command=self.update_data)   
        btn_Update.grid(row=0, column=1, padx=1)

        btn_Delete = create_themed_button(btn_frame, "Delete", command=self.delete_data)   
        btn_Delete.grid(row=0, column=2, padx=1)

        btn_Reset = create_themed_button(btn_frame, "Reset", command=self.reset)   
        btn_Reset.grid(row=0, column=3, padx=1)

        # **************************** Table Frame ************************************
        Table_frame = LabelFrame(self.root, bd=2, relief=RIDGE, text="View Room Details And Search System",
                                 padx=2, font=("times new roman", 12, "bold"),
                                 bg="#1E1E1E", fg="#FFD700")    
        Table_frame.place(x=435, y=50, width=855, height=490)

        lbl_SearchBy = Label(Table_frame, text="Search By", font=("times new roman", 12, "bold"),
                             bg="#1E1E1E", fg="#FFD700")
        lbl_SearchBy.grid(row=1, column=0, sticky=W, padx=2)

        combo_SearchBy = ttk.Combobox(Table_frame, textvariable=self.var_search_by, width=15,
                                       font=("times new roman", 13, "bold"), state="readonly")
        combo_SearchBy["value"] = ("Contact", "Room_No")
        combo_SearchBy.current(0)
        combo_SearchBy.grid(row=1, column=1, padx=2)

        entry_Search = ttk.Entry(Table_frame, textvariable=self.var_search_txt, width=15,
                                 font=("times new roman", 13, "bold"))
        entry_Search.grid(row=1, column=3, padx=2)

        Search_btn = create_themed_button(Table_frame, "Search", command=self.search_data, width=9, font=("times new roman", 14, "bold"))
        Search_btn.grid(row=1, column=4, padx=3)

        Showall_btn = create_themed_button(Table_frame, "Show All", command=self.fetch_data, width=9, font=("times new roman", 14, "bold"))
        Showall_btn.grid(row=1, column=5, padx=3)

        # ************************** Show Data Table *********************************************
        Details_table = LabelFrame(Table_frame, bd=2, relief=RIDGE, padx=2,
                                   font=("times new roman", 12, "bold"),
                                   bg="#1E1E1E", fg="#FFD700")    
        Details_table.place(x=0, y=50, width=835, height=390)

        scroll_x = ttk.Scrollbar(Details_table, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(Details_table, orient=VERTICAL)
        self.Room_Table = ttk.Treeview(
            Details_table,
            column=("contact", "check_in", "check_out", "room_type", "room_no", "meal", "no_of_days", "paid_tax", "sub_total", "total_cost"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.Room_Table.xview)
        scroll_y.config(command=self.Room_Table.yview)
        
        self.Room_Table.heading("contact", text="Contact")
        self.Room_Table.heading("check_in", text="Check-in")
        self.Room_Table.heading("check_out", text="Check-out")
        self.Room_Table.heading("room_type", text="Room Type")
        self.Room_Table.heading("room_no", text="Room No")
        self.Room_Table.heading("meal", text="Meal")
        self.Room_Table.heading("no_of_days", text="No of Days")
        self.Room_Table.heading("paid_tax", text="Tax")
        self.Room_Table.heading("sub_total", text="Sub Total")
        self.Room_Table.heading("total_cost", text="Total Cost")
        self.Room_Table["show"] = "headings"

        for col in ("contact", "check_in", "check_out", "room_type", "room_no", "meal", "no_of_days", "paid_tax", "sub_total", "total_cost"):
            self.Room_Table.column(col, width=100)

        self.Room_Table.pack(fill=BOTH, expand=1)
        self.Room_Table.bind("<ButtonRelease-1>", self.get_cursor)

        # Initialize Database and load existing data
        self.init_db()
        self.fetch_data()

    # ***************** Database Methods *****************
    def init_db(self):
        try:
            conn = sqlite3.connect("hotel_management.db")
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS room_booking (
                    contact TEXT PRIMARY KEY,
                    check_in TEXT,
                    check_out TEXT,
                    room_type TEXT,
                    room_no TEXT,
                    meal TEXT,
                    no_of_days INTEGER,
                    paid_tax REAL,
                    sub_total REAL,
                    total_cost REAL
                )
            """)
            conn.commit()
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"Database Initialization Error: {str(es)}", parent=self.root)

    def fetch_customer_data(self):
        if self.var_contact.get() == "":
            messagebox.showerror("Error", "Please enter Contact Number", parent=self.root)
        else:
            try:
                conn = sqlite3.connect("hotel_management.db")
                cursor = conn.cursor()
                cursor.execute("SELECT name, email FROM customer WHERE mobile=?", (self.var_contact.get(),))
                row = cursor.fetchone()
                if row:
                    messagebox.showinfo("Customer Found", f"Customer Name: {row[0]}\nEmail: {row[1]}", parent=self.root)
                else:
                    messagebox.showwarning("Not Found", "No customer found with this contact number.", parent=self.root)
                conn.close()
            except Exception as es:
                messagebox.showerror("Error", f"Error: {str(es)}", parent=self.root)

    def total_calculator(self):
        in_date = self.var_check_in.get()
        out_date = self.var_check_out.get()

        try:
            d1 = datetime.strptime(in_date, "%d/%m/%Y")
            d2 = datetime.strptime(out_date, "%d/%m/%Y")
            days = abs((d2 - d1).days)
            if days == 0:
                days = 1
            self.var_no_of_days.set(str(days))
        except ValueError:
            try:
                days = int(self.var_no_of_days.get())
            except ValueError:
                messagebox.showerror("Error", "Invalid Date format (Use DD/MM/YYYY) or enter No of Days", parent=self.root)
                return

        # Rates calculation
        room_rates = {"Single": 1000, "Double": 1800, "Luxury": 3000, "Suite": 5000}
        meal_rates = {"Breakfast": 200, "Lunch": 350, "Dinner": 400, "All Inclusive": 800}

        r_price = room_rates.get(self.var_room_type.get(), 1000)
        m_price = meal_rates.get(self.var_meal.get(), 200)

        sub_total = (r_price + m_price) * days
        tax = sub_total * 0.12  # 12% tax
        total = sub_total + tax

        self.var_paid_tax.set(f"Rs. {tax:.2f}")
        self.var_sub_total.set(f"Rs. {sub_total:.2f}")
        self.var_total_cost.set(f"Rs. {total:.2f}")

    def add_data(self):
        if self.var_contact.get() == "" or self.var_check_in.get() == "":
            messagebox.showerror("Error", "All Fields are required", parent=self.root)
        else:
            try:
                conn = sqlite3.connect("hotel_management.db")
                cursor = conn.cursor()
                cursor.execute("INSERT INTO room_booking VALUES (?,?,?,?,?,?,?,?,?,?)", (
                    self.var_contact.get(),
                    self.var_check_in.get(),
                    self.var_check_out.get(),
                    self.var_room_type.get(),
                    self.var_room_no.get(),
                    self.var_meal.get(),
                    self.var_no_of_days.get(),
                    self.var_paid_tax.get(),
                    self.var_sub_total.get(),
                    self.var_total_cost.get()
                ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "Room Booked Successfully", parent=self.root)
            except Exception as es:
                messagebox.showerror("Error", f"Error: {str(es)}", parent=self.root)

    def fetch_data(self):
        try:
            conn = sqlite3.connect("hotel_management.db")
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM room_booking")
            rows = cursor.fetchall()
            self.Room_Table.delete(*self.Room_Table.get_children())
            if len(rows) != 0:
                for row in rows:
                    self.Room_Table.insert("", END, values=row)
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"Error: {str(es)}", parent=self.root)

    def get_cursor(self, event=""):
        cursor_row = self.Room_Table.focus()
        content = self.Room_Table.item(cursor_row)
        row = content.get("values", [])
        if row:
            self.var_contact.set(row[0])
            self.var_check_in.set(row[1])
            self.var_check_out.set(row[2])
            self.var_room_type.set(row[3])
            self.var_room_no.set(row[4])
            self.var_meal.set(row[5])
            self.var_no_of_days.set(row[6])
            self.var_paid_tax.set(row[7])
            self.var_sub_total.set(row[8])
            self.var_total_cost.set(row[9])

    def update_data(self):
        if self.var_contact.get() == "":
            messagebox.showerror("Error", "Please select a booking record", parent=self.root)
        else:
            try:
                conn = sqlite3.connect("hotel_management.db")
                cursor = conn.cursor()
                cursor.execute("""
                    UPDATE room_booking SET
                        check_in=?, check_out=?, room_type=?, room_no=?, meal=?,
                        no_of_days=?, paid_tax=?, sub_total=?, total_cost=?
                    WHERE contact=?
                """, (
                    self.var_check_in.get(),
                    self.var_check_out.get(),
                    self.var_room_type.get(),
                    self.var_room_no.get(),
                    self.var_meal.get(),
                    self.var_no_of_days.get(),
                    self.var_paid_tax.get(),
                    self.var_sub_total.get(),
                    self.var_total_cost.get(),
                    self.var_contact.get()
                ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "Room Booking Updated Successfully", parent=self.root)
            except Exception as es:
                messagebox.showerror("Error", f"Error: {str(es)}", parent=self.root)

    def delete_data(self):
        if self.var_contact.get() == "":
            messagebox.showerror("Error", "Contact number required to delete booking", parent=self.root)
        else:
            mDelete = messagebox.askyesno("Delete Booking", "Do you want to delete this room booking?", parent=self.root)
            if mDelete:
                try:
                    conn = sqlite3.connect("hotel_management.db")
                    cursor = conn.cursor()
                    cursor.execute("DELETE FROM room_booking WHERE contact=?", (self.var_contact.get(),))
                    conn.commit()
                    conn.close()
                    self.reset()
                    self.fetch_data()
                    messagebox.showinfo("Success", "Booking Deleted Successfully", parent=self.root)
                except Exception as es:
                    messagebox.showerror("Error", f"Error: {str(es)}", parent=self.root)

    def reset(self):
        self.var_contact.set("")
        self.var_check_in.set("")
        self.var_check_out.set("")
        self.var_room_type.set("Single")
        self.var_room_no.set("101")
        self.var_meal.set("Breakfast")
        self.var_no_of_days.set("")
        self.var_paid_tax.set("")
        self.var_sub_total.set("")
        self.var_total_cost.set("")

    def search_data(self):
        search_by = self.var_search_by.get()
        search_txt = self.var_search_txt.get().strip()

        if search_txt == "":
            messagebox.showerror("Error", "Please enter search text", parent=self.root)
            return

        col_map = {"Contact": "contact", "Room_No": "room_no"}
        db_col = col_map.get(search_by, "contact")

        try:
            conn = sqlite3.connect("hotel_management.db")
            cursor = conn.cursor()
            cursor.execute(f"SELECT * FROM room_booking WHERE {db_col} LIKE ?", (f"%{search_txt}%",))
            rows = cursor.fetchall()
            self.Room_Table.delete(*self.Room_Table.get_children())
            if len(rows) != 0:
                for row in rows:
                    self.Room_Table.insert("", END, values=row)
            else:
                messagebox.showinfo("Search", "No matching room bookings found", parent=self.root)
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"Error: {str(es)}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = RoomBooking(root)
    root.mainloop()
