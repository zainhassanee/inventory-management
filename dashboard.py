from tkinter import*
from PIL import Image,ImageTk #pip install pillow
from employee import employeeclass
from supplier import supplierclass
from category import categoryclass
from product import productclass
from sales import salesclass
class IMS:

    def __init__(self,root) :
        self.root=root
        self.root.config(bg="white")
        self.root.geometry("1300x650+0+0")
        

        #    top title 
        self.root.title("Inventory Management System | Develop by Zain Group")
        # title
        self.icon_title=PhotoImage(file="photos/cart logo.png",)
        title=Label(self.root,text="Inventory Management System ",compound=LEFT,image=self.icon_title, font=("times new roman ",40,"bold"),bg="dark blue",fg="#FFFFFF",padx=20,anchor="w").place(x=0,y=0,relwidth=1,height=70 )
        
        # boutton logout
        btn_logout=Button(self.root,text="Logout",font=("times new roman",15,"bold",),bg="yellow",cursor="hand2").place(x=1100,y=5,height=50,width=150)

        # CLOCK
        self.lbl_clock=Label(self.root,text=" Welcome to Inventory Management System \t\t Date :DD-MM-YYYY \t\t Time : HH:MM:SS ", font=("times new roman ",15,),bg="#808080",fg="#FFFFFF")
        self.lbl_clock.place(x=0,y=70,relwidth=1,height=30)

        # LEFT menu 
        # logo 
        self.MenuLogo=Image.open("photos/menu.png")
        self.MenuLogo=self.MenuLogo.resize((150,150))
        self.MenuLogo=ImageTk.PhotoImage(self.MenuLogo)

        LeftMenu=Frame(self.root,bd=2,relief=RIDGE,bg="White")
        LeftMenu.place(x=0,y=102,width=200,height=565)
        
        lbl_menuLogo=Label(LeftMenu,image=self.MenuLogo)
        lbl_menuLogo.pack(side=TOP,fill=X )  

        lbl_menu=Label(LeftMenu,text="Menu",font=("times new roman",20),bg="lime").pack(side=TOP,fill=X)
        btn_employee=Button(LeftMenu,text=">> Employee",command=self.employee, compound=LEFT,padx=5,font=("times new roman",20,"bold"),bg="white",bd=3,cursor="hand2").pack(side=TOP,fill=X)
        btn_supplier=Button(LeftMenu,text=">> Suppplier",command=self.supplier, compound=LEFT,padx=5,font=("times new roman",20,"bold"),bg="white",bd=3,cursor="hand2").pack(side=TOP,fill=X)
        btn_category=Button(LeftMenu,text=">> Catagory",command=self.category, compound=LEFT,padx=5,font=("times new roman",20,"bold"),bg="white",bd=3,cursor="hand2").pack(side=TOP,fill=X)
        btn_product=Button(LeftMenu,text=">> Product",command=self.product, compound=LEFT,padx=5,font=("times new roman",20,"bold"),bg="white",bd=3,cursor="hand2").pack(side=TOP,fill=X)
        btn_sales=Button(LeftMenu,text=">> Sales",command=self.sales, compound=LEFT,padx=5,font=("times new roman",20,"bold"),bg="white",bd=3,cursor="hand2").pack(side=TOP,fill=X)
        btn_exit=Button(LeftMenu,text=">> Exit", compound=LEFT,padx=5,font=("times new roman",20,"bold"),bg="white",bd=3,cursor="hand2").pack(side=TOP,fill=X)

        
        self.lbl_employee=Label(self.root,text="Total Employee \n [0] ",bd=5,relief=RIDGE,bg="blue",fg="white",font=("goudy old style",20,"bold"))
        self.lbl_employee.place(x=275,y=120,height=150,width=300)

        self.lbl_supplier=Label(self.root,text="Total Supplier \n [0] ",bd=5,relief=RIDGE,bg="orange",fg="white",font=("goudy old style",20,"bold"))
        self.lbl_supplier.place(x=625,y=120,height=150,width=300)

        self.lbl_catagory=Label(self.root,text="Total Catagory \n [0] ",bd=5,relief=RIDGE,bg="green",fg="white",font=("goudy old style",20,"bold"))
        self.lbl_catagory.place(x=975,y=120,height=150,width=300)

        self.lbl_product=Label(self.root,text="Total Products \n [0] ",bd=5,relief=RIDGE,bg="brown",fg="white",font=("goudy old style",20,"bold"))
        self.lbl_product.place(x=275,y=300,height=150,width=300)

        self.lbl_sales=Label(self.root,text="Total sales \n [0] ",bd=5,relief=RIDGE,bg="red",fg="white",font=("goudy old style",20,"bold"))
        self.lbl_sales.place(x=625,y=300,height=150,width=300)



        # footer
        self.lbl_Footer=Label(self.root,text=" Inventory Management System | Develop by  Zain \n For Any Technical Issue Contact: +923434971958 ", font=("times new roman ",12,),bg="#808080",fg="#FFFFFF").pack(side=BOTTOM,fill=X)
    
# ==============================================================================================================
    def employee(self):
       self.new_win=Toplevel(self.root)
       self.new_obj=employeeclass(self.new_win)


    def supplier(self):
       self.new_win=Toplevel(self.root)
       self.new_obj=supplierclass(self.new_win)
       


    def category(self):
       self.new_win=Toplevel(self.root)
       self.new_obj=categoryclass(self.new_win)
       

    def product(self):
       self.new_win=Toplevel(self.root)
       self.new_obj=productclass(self.new_win)

    def sales(self):
       self.new_win=Toplevel(self.root)
       self.new_obj=salesclass(self.new_win)    

if __name__=="__main__":
  root=Tk()
  # root.geometry("1300x700")
  obj=IMS(root)
  root.mainloop()