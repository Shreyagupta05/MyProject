import os
from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk, messagebox
import sqlite3
try:
    # pyrefly: ignore [missing-import]
    import mysql.connector
except ImportError:
    mysql = None

import random

class Cust_Win:
    def __init__(self, root):
        self.root = root
        self.root.title("Hotel Management System - Customer Details")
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
        self.var_ref = StringVar()
        x = random.randint(1000, 9999)
        self.var_ref.set(str(x))
        self.var_Cust_name = StringVar()
        self.var_Cust_mother_name = StringVar()
        self.var_Cust_Father_name = StringVar()
        self.var_Cust_Gender = StringVar()
        self.var_Cust_mobile = StringVar()
        self.var_Cust_email = StringVar()
        self.var_Cust_nationality = StringVar()
        self.var_Cust_address = StringVar()
        self.var_Cust_idproof = StringVar()
        self.var_Cust_id_number = StringVar()
        self.var_Cust_post = StringVar()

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
            text="ADD CUSTOMER DETAILS",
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
        labelframeleft = LabelFrame(self.root, bd=2, relief=RIDGE, text="Customer Details",
                                    padx=2, font=("times new roman", 12, "bold"),
                                    bg="#1E1E1E", fg="#FFD700")    
        labelframeleft.place(x=5, y=50, width=425, height=490)

        # ******************************** label and entrys *****************************************
        # Customer Ref (Row 0)
        lbl_cust_ref = Label(labelframeleft, text="Customer Ref", pady=4, padx=2,
                             font=("times new roman", 12, "bold"), bg="#1E1E1E", fg="#FFD700")
        lbl_cust_ref.grid(row=0, column=0, sticky=W)

        entry_ref = ttk.Entry(labelframeleft, textvariable=self.var_ref, width=29,
                              font=("times new roman", 13, "bold"), state="readonly")
        entry_ref.grid(row=0, column=1)

        # Cust name (Row 1)
        lbl_cust_name = Label(labelframeleft, text="Customer Name:", pady=4, padx=2,
                              font=("times new roman", 12, "bold"), bg="#1E1E1E", fg="#FFD700")
        lbl_cust_name.grid(row=1, column=0, sticky=W)

        entry_cname = ttk.Entry(labelframeleft, textvariable=self.var_Cust_name, width=29,
                                font=("times new roman", 13, "bold"))
        entry_cname.grid(row=1, column=1)

        # Mother name (Row 2)
        lbl_cust_mother = Label(labelframeleft, text="Mother Name:", pady=4, padx=2,
                                font=("times new roman", 12, "bold"), bg="#1E1E1E", fg="#FFD700")
        lbl_cust_mother.grid(row=2, column=0, sticky=W)

        entry_mother = ttk.Entry(labelframeleft, textvariable=self.var_Cust_mother_name, width=29,
                                 font=("times new roman", 13, "bold"))
        entry_mother.grid(row=2, column=1)

        # Father name (Row 3)
        lbl_cust_father = Label(labelframeleft, text="Father Name:", pady=4, padx=2,
                                font=("times new roman", 12, "bold"), bg="#1E1E1E", fg="#FFD700")
        lbl_cust_father.grid(row=3, column=0, sticky=W)

        entry_father = ttk.Entry(labelframeleft, textvariable=self.var_Cust_Father_name, width=29,
                                 font=("times new roman", 13, "bold"))
        entry_father.grid(row=3, column=1)

        # Gender combobox (Row 4)
        lbl_cust_gender = Label(labelframeleft, text="Gender:", pady=4, padx=2,
                                font=("times new roman", 12, "bold"), bg="#1E1E1E", fg="#FFD700")
        lbl_cust_gender.grid(row=4, column=0, sticky=W)
        combo_gender = ttk.Combobox(labelframeleft, textvariable=self.var_Cust_Gender, width=27,
                                     font=("times new roman", 13, "bold"), state="readonly")
        combo_gender["value"] = ("Male", "Female", "Other")
        combo_gender.current(0)
        combo_gender.grid(row=4, column=1)

        # PostCode (Row 5)
        lbl_cust_Postcode = Label(labelframeleft, text="Postcode:", pady=4, padx=2,
                                  font=("times new roman", 12, "bold"), bg="#1E1E1E", fg="#FFD700")
        lbl_cust_Postcode.grid(row=5, column=0, sticky=W)
        entry_Postcode = ttk.Entry(labelframeleft, textvariable=self.var_Cust_post, width=29,
                                   font=("times new roman", 13, "bold"))
        entry_Postcode.grid(row=5, column=1)

        # Mobile no. (Row 6)
        lbl_cust_Mobile_no = Label(labelframeleft, text="Mobile :", pady=4, padx=2,
                                   font=("times new roman", 12, "bold"), bg="#1E1E1E", fg="#FFD700")
        lbl_cust_Mobile_no.grid(row=6, column=0, sticky=W)
        entry_Mobile_no = ttk.Entry(labelframeleft, textvariable=self.var_Cust_mobile, width=29,
                                    font=("times new roman", 13, "bold"))
        entry_Mobile_no.grid(row=6, column=1)

        # Email (Row 7)
        lbl_cust_Email = Label(labelframeleft, text="Email :", pady=4, padx=2,
                               font=("times new roman", 12, "bold"), bg="#1E1E1E", fg="#FFD700")
        lbl_cust_Email.grid(row=7, column=0, sticky=W)
        entry_Email = ttk.Entry(labelframeleft, textvariable=self.var_Cust_email, width=29,
                                font=("times new roman", 13, "bold"))
        entry_Email.grid(row=7, column=1)

        # Nationality (Row 8)
        lbl_cust_Nationality = Label(labelframeleft, text="Nationality:", pady=4, padx=2,
                                      font=("times new roman", 12, "bold"), bg="#1E1E1E", fg="#FFD700")
        lbl_cust_Nationality.grid(row=8, column=0, sticky=W)

        combo_Nationality = ttk.Combobox(labelframeleft, width=27, textvariable=self.var_Cust_nationality,
                                         font=("times new roman", 13, "bold"), state="readonly")
        combo_Nationality["value"] = ( 
            "India", "United States", "United Kingdom", "Canada", "Australia",
            "Germany", "France", "Italy", "Japan", "China", "Brazil",
            "South Africa", "Russia", "Mexico", "Singapore"
        )
        combo_Nationality.current(0)
        combo_Nationality.grid(row=8, column=1)

        # ID Proof Type (Row 9)
        lbl_cust_idproof = Label(labelframeleft, text="ID Proof Type:", pady=4, padx=2,
                                 font=("times new roman", 12, "bold"), bg="#1E1E1E", fg="#FFD700")
        lbl_cust_idproof.grid(row=9, column=0, sticky=W)

        combo_idproof = ttk.Combobox(labelframeleft, textvariable=self.var_Cust_idproof, width=27,
                                     font=("times new roman", 13, "bold"), state="readonly")
        combo_idproof["value"] = (
            "Aadhaar Card", "PAN Card", "Voter ID", "Passport", "Driving License",
            "Bank Passbook with photo", "Post Office Passbook with photo",
            "Utility Bills (Electricity, Water, Gas)", "Ration Card",
            "Property Tax Receipt", "Student ID", "Employee ID"
        )
        combo_idproof.current(0)
        combo_idproof.grid(row=9, column=1)

        # ID Number (Row 10)
        lbl_cust_idNumber = Label(labelframeleft, text="ID Number:", pady=4, padx=2,
                                  font=("times new roman", 12, "bold"), bg="#1E1E1E", fg="#FFD700")
        lbl_cust_idNumber.grid(row=10, column=0, sticky=W)

        entry_idNumber = ttk.Entry(labelframeleft, textvariable=self.var_Cust_id_number, width=29,
                                   font=("times new roman", 13, "bold"))
        entry_idNumber.grid(row=10, column=1)

        # Address (Row 11)
        lbl_cust_Adress = Label(labelframeleft, text="Address:", pady=4, padx=2,
                                font=("times new roman", 12, "bold"), bg="#1E1E1E", fg="#FFD700")
        lbl_cust_Adress.grid(row=11, column=0, sticky=W)

        entry_Adress = ttk.Entry(labelframeleft, textvariable=self.var_Cust_address, width=29,
                                 font=("times new roman", 13, "bold"))
        entry_Adress.grid(row=11, column=1)

        # ************************** btnframe *******************************************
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
        Table_frame = LabelFrame(self.root, bd=2, relief=RIDGE, text="View Details And Search System",
                                 padx=2, font=("times new roman", 12, "bold"),
                                 bg="#1E1E1E", fg="#FFD700")    
        Table_frame.place(x=435, y=50, width=855, height=490)

        lbl_SearchBy = Label(Table_frame, text="Search By", font=("times new roman", 12, "bold"),
                             bg="#1E1E1E", fg="#FFD700")
        lbl_SearchBy.grid(row=1, column=0, sticky=W, padx=2)

        combo_SearchBy = ttk.Combobox(Table_frame, textvariable=self.var_search_by, width=15,
                                       font=("times new roman", 13, "bold"), state="readonly")
        combo_SearchBy["value"] = ("Mobile", "Ref")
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
        self.Cust_Details_table = ttk.Treeview(
            Details_table,
            column=("Ref", "name", "mother_name", "father_name", "gender", "post", "mobile", "email", "nationality", "idproof", "idnumber", "address"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.Cust_Details_table.xview)
        scroll_y.config(command=self.Cust_Details_table.yview)
        
        self.Cust_Details_table.heading("Ref", text="Refer No")
        self.Cust_Details_table.heading("name", text="Name")
        self.Cust_Details_table.heading("mother_name", text="Mother Name")
        self.Cust_Details_table.heading("father_name", text="Father Name")
        self.Cust_Details_table.heading("gender", text="Gender")
        self.Cust_Details_table.heading("post", text="Post Code")
        self.Cust_Details_table.heading("mobile", text="Mobile No")
        self.Cust_Details_table.heading("email", text="Email")
        self.Cust_Details_table.heading("nationality", text="Nationality")
        self.Cust_Details_table.heading("idproof", text="ID Proof Type")
        self.Cust_Details_table.heading("idnumber", text="ID Number")
        self.Cust_Details_table.heading("address", text="Address")
        self.Cust_Details_table["show"] = "headings"

        # Define column widths
        for col in ("Ref", "name", "mother_name", "father_name", "gender", "post", "mobile", "email", "nationality", "idproof", "idnumber", "address"):
            self.Cust_Details_table.column(col, width=100)

        self.Cust_Details_table.pack(fill=BOTH, expand=1)
        self.Cust_Details_table.bind("<ButtonRelease-1>", self.get_cursor)

        # Initialize Database and load existing data
        self.init_db()
        self.fetch_data()

    # ***************** Database Methods *****************
    def init_db(self):
        try:
            conn = sqlite3.connect("hotel_management.db")
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS customer (
                    ref TEXT PRIMARY KEY,
                    name TEXT,
                    mother_name TEXT,
                    father_name TEXT,
                    gender TEXT,
                    post TEXT,
                    mobile TEXT,
                    email TEXT,
                    nationality TEXT,
                    idproof TEXT,
                    idnumber TEXT,
                    address TEXT
                )
            """)
            conn.commit()
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"Database Initialization Error: {str(es)}", parent=self.root)

    def add_data(self):
        if self.var_Cust_mobile.get() == "" or self.var_Cust_name.get() == "":
            messagebox.showerror("Error", "All Fields are required (Name & Mobile)", parent=self.root)
        else:
            try:
                conn = sqlite3.connect("hotel_management.db")
                cursor = conn.cursor()
                cursor.execute("INSERT INTO customer VALUES (?,?,?,?,?,?,?,?,?,?,?,?)", (
                    self.var_ref.get(),
                    self.var_Cust_name.get(),
                    self.var_Cust_mother_name.get(),
                    self.var_Cust_Father_name.get(),
                    self.var_Cust_Gender.get(),
                    self.var_Cust_post.get(),
                    self.var_Cust_mobile.get(),
                    self.var_Cust_email.get(),
                    self.var_Cust_nationality.get(),
                    self.var_Cust_idproof.get(),
                    self.var_Cust_id_number.get(),
                    self.var_Cust_address.get()
                ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "Customer Details Added Successfully", parent=self.root)
            except Exception as es:
                messagebox.showerror("Error", f"Error: {str(es)}", parent=self.root)

    def fetch_data(self):
        try:
            conn = sqlite3.connect("hotel_management.db")
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM customer")
            rows = cursor.fetchall()
            self.Cust_Details_table.delete(*self.Cust_Details_table.get_children())
            if len(rows) != 0:
                for row in rows:
                    self.Cust_Details_table.insert("", END, values=row)
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"Error: {str(es)}", parent=self.root)

    def get_cursor(self, event=""):
        cursor_row = self.Cust_Details_table.focus()
        content = self.Cust_Details_table.item(cursor_row)
        row = content.get("values", [])
        if row:
            self.var_ref.set(row[0])
            self.var_Cust_name.set(row[1])
            self.var_Cust_mother_name.set(row[2])
            self.var_Cust_Father_name.set(row[3])
            self.var_Cust_Gender.set(row[4])
            self.var_Cust_post.set(row[5])
            self.var_Cust_mobile.set(row[6])
            self.var_Cust_email.set(row[7])
            self.var_Cust_nationality.set(row[8])
            self.var_Cust_idproof.set(row[9])
            self.var_Cust_id_number.set(row[10])
            self.var_Cust_address.set(row[11])

    def update_data(self):
        if self.var_Cust_mobile.get() == "":
            messagebox.showerror("Error", "Please select a record or enter Mobile Number", parent=self.root)
        else:
            try:
                conn = sqlite3.connect("hotel_management.db")
                cursor = conn.cursor()
                cursor.execute("""
                    UPDATE customer SET
                        name=?, mother_name=?, father_name=?, gender=?, post=?,
                        mobile=?, email=?, nationality=?, idproof=?, idnumber=?, address=?
                    WHERE ref=?
                """, (
                    self.var_Cust_name.get(),
                    self.var_Cust_mother_name.get(),
                    self.var_Cust_Father_name.get(),
                    self.var_Cust_Gender.get(),
                    self.var_Cust_post.get(),
                    self.var_Cust_mobile.get(),
                    self.var_Cust_email.get(),
                    self.var_Cust_nationality.get(),
                    self.var_Cust_idproof.get(),
                    self.var_Cust_id_number.get(),
                    self.var_Cust_address.get(),
                    self.var_ref.get()
                ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "Customer Details Updated Successfully", parent=self.root)
            except Exception as es:
                messagebox.showerror("Error", f"Error: {str(es)}", parent=self.root)

    def delete_data(self):
        if self.var_ref.get() == "":
            messagebox.showerror("Error", "Customer Reference required to delete", parent=self.root)
        else:
            mDelete = messagebox.askyesno("Delete Customer", "Do you want to delete this customer record?", parent=self.root)
            if mDelete:
                try:
                    conn = sqlite3.connect("hotel_management.db")
                    cursor = conn.cursor()
                    cursor.execute("DELETE FROM customer WHERE ref=?", (self.var_ref.get(),))
                    conn.commit()
                    conn.close()
                    self.reset()
                    self.fetch_data()
                    messagebox.showinfo("Success", "Customer Record Deleted Successfully", parent=self.root)
                except Exception as es:
                    messagebox.showerror("Error", f"Error: {str(es)}", parent=self.root)

    def reset(self):
        x = random.randint(1000, 9999)
        self.var_ref.set(str(x))
        self.var_Cust_name.set("")
        self.var_Cust_mother_name.set("")
        self.var_Cust_Father_name.set("")
        self.var_Cust_Gender.set("Male")
        self.var_Cust_mobile.set("")
        self.var_Cust_email.set("")
        self.var_Cust_nationality.set("India")
        self.var_Cust_idproof.set("Aadhaar Card")
        self.var_Cust_id_number.set("")
        self.var_Cust_address.set("")
        self.var_Cust_post.set("")

    def search_data(self):
        search_by = self.var_search_by.get()
        search_txt = self.var_search_txt.get().strip()

        if search_txt == "":
            messagebox.showerror("Error", "Please enter search text", parent=self.root)
            return

        col_map = {"Mobile": "mobile", "Ref": "ref"}
        db_col = col_map.get(search_by, "mobile")

        try:
            conn = sqlite3.connect("hotel_management.db")
            cursor = conn.cursor()
            cursor.execute(f"SELECT * FROM customer WHERE {db_col} LIKE ?", (f"%{search_txt}%",))
            rows = cursor.fetchall()
            self.Cust_Details_table.delete(*self.Cust_Details_table.get_children())
            if len(rows) != 0:
                for row in rows:
                    self.Cust_Details_table.insert("", END, values=row)
            else:
                messagebox.showinfo("Search", "No matching records found", parent=self.root)
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"Error: {str(es)}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = Cust_Win(root)
    root.mainloop()
