from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk

class Cust_Win:
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Management System")
        self.root.geometry("1295x550+230+235")

        # ******************************* Title *******************************
        lab_title = Label(
            self.root,
            text="ADD CUSTOMER DETAILS",
            font=("times new roman", 18, "bold"),
            bg="black",
            fg="gold"
        )
        lab_title.place(x=0, y=0, width=1295, height=50)

        # ******************************* Logo *******************************
        img2 = Image.open(r"C:\Users\shreya\OneDrive\Desktop\HotelMangementSystem\image\logo.png")
        img2 = img2.resize((230, 140), Image.Resampling.LANCZOS)

        # Convert white background to transparent
        img2 = img2.convert("RGBA")
        datas = img2.getdata()

        newData = []
        for item in datas:
            # Agar pixel white hai to transparent kar do
            if item[0] > 200 and item[1] > 200 and item[2] > 200:
                newData.append((0, 0, 0, 0))  # transparent
            else:
                newData.append(item)
        img2.putdata(newData)

        # Create black background and paste logo
        bg = Image.new("RGB", (230, 140), "black")
        bg.paste(img2, (0, 0), img2)  # ab transparent part black dikhega

        self.photoimg2 = ImageTk.PhotoImage(bg)

        lab_logo = Label(self.root, image=self.photoimg2, bd=4, relief=RIDGE, bg="black")
        lab_logo.place(x=0, y=0, width=230, height=52)
        #**************************LableFrame******************************
        labelframeleft=LabelFrame(self.root,bd=2,relief=RIDGE,text="Customer Details",padx=2,font=("times new roman", 12 ,"bold"))    
        labelframeleft.place(x=5,y=50,width=425,height=490)
        #********************************label and entrys*****************************************
        #Customer Ref
        lbl_cust_ref=Label(labelframeleft,text="Customer Ref",pady=6,padx=2,font=("times new roman", 12 ,"bold"))
        lbl_cust_ref.grid(row=0,column=0,sticky=W)
        

        entry_ref=ttk.Entry(labelframeleft,width=29,font=("times new roman",13,"bold"))
        entry_ref.grid(row=0,column=1)

        #cust name
        #*************************************************************************
        lbl_cust_name=Label(labelframeleft,text="Customer Name:",pady=6,padx=2,font=("times new roman", 12 ,"bold"))
        lbl_cust_name.grid(row=1,column=0,sticky=W)
        

        entry_cname=ttk.Entry(labelframeleft,width=29,font=("times new roman",13,"bold"))
        entry_cname.grid(row=1,column=1)
        #mother name 
        #*************************************************************************
        lbl_cust_mother=Label(labelframeleft,text="Mother Name:",pady=6,padx=2,font=("times new roman", 12 ,"bold"))
        lbl_cust_mother.grid(row=2,column=0,sticky=W)
        

        entry_mother=ttk.Entry(labelframeleft,width=29,font=("times new roman",13,"bold"))
        entry_mother.grid(row=2,column=1)

        #gender combobox
        #*************************************************************************
        lbl_cust_gender=Label(labelframeleft,text="Gender:",pady=6,padx=2,font=("times new roman", 12 ,"bold"))
        lbl_cust_gender.grid(row=3,column=0,sticky=W)
        combo_SearchBy=ttk.Combobox(labelframeleft,width=29,font=("times new roman",13,"bold"),state="readonly")
        combo_SearchBy["value"]=("Male","Female","other")
        combo_SearchBy.current(0)
        combo_SearchBy.grid(row=3,column=1)



          #PostCode
        #*************************************************************************
        lbl_cust_Postcode=Label(labelframeleft,text="Postode:",pady=6,padx=2,font=("times new roman", 12 ,"bold"))
        lbl_cust_Postcode.grid(row=4,column=0,sticky=W)
        entry_Postcode=ttk.Entry(labelframeleft,width=29,font=("times new roman",13,"bold"))
        entry_Postcode.grid(row=4,column=1)
         #Mobile no.
        #*************************************************************************
        lbl_cust_Mobile_no=Label(labelframeleft,text="Mobile :",pady=6,padx=2,font=("times new roman", 12 ,"bold"))
        lbl_cust_Mobile_no.grid(row=5,column=0,sticky=W)
        entry_Mobile_no=ttk.Entry(labelframeleft,width=29,font=("times new roman",13,"bold"))
        entry_Mobile_no.grid(row=5,column=1)


         #Email
        #*************************************************************************
        lbl_cust_Email=Label(labelframeleft,text="Email :",pady=6,padx=2,font=("times new roman", 12 ,"bold"))
        lbl_cust_Email.grid(row=6,column=0,sticky=W)
        entry_Email=ttk.Entry(labelframeleft,width=29,font=("times new roman",13,"bold"))
        entry_Email.grid(row=6,column=1)


        #Nationality
#*************************************************************************
        lbl_cust_Nationality = Label(labelframeleft,text="Nationality:",pady=6, padx=2,font=("times new roman", 12, "bold"))
        lbl_cust_Nationality.grid(row=7, column=0, sticky=W)

        combo_Nationality=ttk.Combobox(labelframeleft,width=29,font=("times new roman",13,"bold"),state="readonly")
        combo_Nationality["value"]=( 
    "India",
    "United States",
    "United Kingdom",
    "Canada",
    "Australia",
    "Germany",
    "France",
    "Italy",
    "Japan",
    "China",
    "Brazil",
    "South Africa",
    "Russia",
    "Mexico",
    "Singapore"

)
        combo_Nationality.current(0)
        combo_Nationality.grid(row=7,column=1)



#ID Proof Type
#*************************************************************************
        lbl_cust_idproof = Label(labelframeleft,text="ID Proof Type:",pady=6, padx=2,font=("times new roman", 12, "bold"))
        lbl_cust_idproof.grid(row=8, column=0, sticky=W)

        combo_idproof=ttk.Combobox(labelframeleft,width=29,font=("times new roman",13,"bold"),state="readonly")
        combo_idproof["value"]= (
    "Aadhaar Card",
    "PAN Card",
    "Voter ID",
    "Passport",
    "Driving License",
    "Bank Passbook with photo",
    "Post Office Passbook with photo",
    "Utility Bills (Electricity, Water, Gas)",
    "Ration Card",
    "Property Tax Receipt",
    "Student ID",
    "Employee ID"
        )
        combo_idproof.current(0)
        combo_idproof.grid(row=8,column=1)

#ID Number
#*************************************************************************
        lbl_cust_idNumber = Label(labelframeleft,text="ID Number:",pady=6, padx=2,font=("times new roman", 12, "bold"))
        lbl_cust_idNumber.grid(row=9, column=0, sticky=W)

        entry_idNumber = ttk.Entry(labelframeleft,width=27,font=("times new roman", 13, "bold"),state="readonly")
        entry_idNumber.grid(row=9, column=1)
# Adress
#*************************************************************************
        lbl_cust_Adress = Label(labelframeleft,text="Adress:",pady=6, padx=2,font=("times new roman", 12, "bold"))
        lbl_cust_Adress.grid(row=10, column=0, sticky=W)

        entry_Adress = ttk.Entry(labelframeleft,width=27,font=("times new roman", 13, "bold"),state="readonly")
        entry_Adress.grid(row=10, column=1)

#**************************btnframe*******************************************
        btn_frame=Frame(labelframeleft,bd=2,relief=RIDGE)
        btn_frame.place(x=0,y=400,width=412,height=40)
        


        btn_Add=Button(btn_frame,text="Add", font=("arial",12,"bold"), bg="black",fg="gold",width=9)   
        btn_Add.grid(row=0,column=0,padx=1)
        
        btn_Update=Button(btn_frame,text="Update", font=("arial",12,"bold"), bg="black",fg="gold",width=9)   
        btn_Update.grid(row=0,column=1,padx=1)

        btn_Delete=Button(btn_frame,text="Delete", font=("arial",12,"bold"), bg="black",fg="gold",width=9)   
        btn_Delete.grid(row=0,column=2,padx=1)

        btn_Reset=Button(btn_frame,text="Reset", font=("arial",12,"bold"), bg="black",fg="gold",width=9)   
        btn_Reset.grid(row=0,column=3,padx=1)
#****************************Table Frame************************************
        Table_frame=LabelFrame(self.root,bd=2,relief=RIDGE,text="ViewsDetails And Search System",padx=2,font=("times new roman", 12 ,"bold"))    
        Table_frame.place(x=435,y=50,width=855,height=490)
        lbl_SearchBy= Label(Table_frame,text="Search By",font=("times new roman", 12, "bold"),bg="red",fg="white")
        lbl_SearchBy.grid(row=1, column=0, sticky=W,padx=2)
        combo_SearchBy=ttk.Combobox(Table_frame,width=15,font=("times new roman",13,"bold"),state="readonly")
        combo_SearchBy["value"]=("Mobile_No.","Ref_No.")
        combo_SearchBy.current(0)
        combo_SearchBy.grid(row=1,column=1,padx=2)
        entry_Search = ttk.Entry(Table_frame,width=15,font=("times new roman", 13, "bold"))
        entry_Search.grid(row=1, column=3)

        Search_btn = Button(Table_frame, text="Search", 
                          width=9, font=("times new roman", 14),
                          bg="black", fg="gold", bd=0, cursor="hand1", relief=RIDGE)
        Search_btn.grid(row=1, column=4, padx=3)
        Showall_btn = Button(Table_frame, text="Show All",
                          width=9, font=("times new roman", 14),
                          bg="black", fg="gold", bd=0, cursor="hand1", relief=RIDGE)
        Showall_btn.grid(row=1, column=5, padx=3)
#**************************Show Data Table*********************************************
        Details_table=LabelFrame(Table_frame,bd=2,relief=RIDGE,padx=2,font=("times new roman", 12 ,"bold"))    
        Details_table.place(x=0,y=50,width=600,height=350)
        scroll_x=ttk.Scrollbar(Details_table,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(Details_table,orient=VERTICAL)
        self.Cust_Details_table=ttk.Treeview(Details_table,column=("Ref","name","mother_name","father_name","gender","post","mobile","email","nationality","idproof","idnumber","address"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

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
        self.Cust_Details_table["show"]="headings"
        # Define column widths
        self.Cust_Details_table.column("Ref", width=100)
        self.Cust_Details_table.column("name", width=100)
        self.Cust_Details_table.column("mother_name", width=100)
        self.Cust_Details_table.column("father_name", width=100)
        self.Cust_Details_table.column("gender", width=100)
        self.Cust_Details_table.column("post", width=100)
        self.Cust_Details_table.column("mobile", width=100)
        self.Cust_Details_table.column("email", width=100)
        self.Cust_Details_table.column("nationality", width=100)
        self.Cust_Details_table.column("idproof", width=100)
        self.Cust_Details_table.column("idnumber", width=100)
        self.Cust_Details_table.column("address", width=100)
        self.Cust_Details_table.pack(fill=BOTH,expand=1)
if __name__ == "__main__":
    root = Tk()
    obj = Cust_Win(root)
    root.mainloop()
