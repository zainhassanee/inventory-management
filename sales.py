from tkinter import*
from PIL import Image,ImageTk
from tkinter import ttk,messagebox
import sqlite3
import os
class salesclass:
    def __init__(self,root) :
        self.root=root
        self.root.config(bg="white")
        self.root.geometry("1075x475+200+130")

        #    top title 
        self.root.title("Inventory Management System | Develop by Zain Group")
        self.root.focus_force()

        # +===== variable=======
        self.bill_list=[]
        self.var_invoice=StringVar()


 
        # ===========title==
        lbl_title=Label(self.root,text="Views Customers Bills ",bg="darkblue",fg="white",font=("goudy old style",30,"bold"),bd=3,relief=RIDGE).pack(side=TOP,fill=X,padx=10,pady=20)

        lbl_invoice=Label(self.root,text="Invoice No.",font=("times new roman",15,),bg="white").place(x=60,y=100)
        txt_invoice=Entry(self.root,textvariable=self.var_invoice,font=("times new roman",15,),bg="lightyellow").place(x=160,y=100,width=180,height=28)


        btn_search=Button(self.root,text="Search",command=self.search,font=("times new roman ",15,"bold"),bg= "#2196f3",fg="white",cursor="hand2").place(x=360,y=100,width=120,height=28)
        btn_clear=Button(self.root,text="Clear",command=self.clear,font=("times new roman ",15,"bold"),bg= "lightgray",cursor="hand2").place(x=490,y=100,width=120,height=28)


        # ========billlist====
        sales_frame=Frame(self.root,bd=3,relief=RIDGE)
        sales_frame.place(x=50,y=140,width=200,height=330)


        Scrolly=Scrollbar(sales_frame,orient=VERTICAL)
        


        self.sales_list=Listbox(sales_frame,font=("goudy old style",15),bg="white",yscrollcommand=Scrolly.set)
        Scrolly.pack(side=RIGHT,fill=Y)
        Scrolly.config(command=self.sales_list.yview)
        self.sales_list.pack(fill=BOTH,expand=1)

        self.sales_list.bind("<ButtonRelease-1>",self.get_data)

        # =======billarea====

        bill_frame=Frame(self.root,bd=3,relief=RIDGE)
        bill_frame.place(x=280,y=140,width=410,height=330)

        lbl_title2=Label(bill_frame,text=" Customers Bill Area ",bg="orange",font=("goudy old style",20,"bold")).pack(side=TOP,fill=X,)


        Scrolly2=Scrollbar(bill_frame,orient=VERTICAL)
        
        self.bill_area=Listbox(bill_frame,font=("goudy old style",15),bg="lightyellow",yscrollcommand=Scrolly2.set)
        Scrolly2.pack(side=RIGHT,fill=Y)
        Scrolly2.config(command=self.bill_area.yview)
        self.bill_area.pack(fill=BOTH,expand=1)
        

        # ==========images========
        self.bill_photo=Image.open("photos/bill.png")
        self.bill_photo=self.bill_photo.resize((350,350))
        self.bill_photo=ImageTk.PhotoImage(self.bill_photo)

        lbl_image=Label(self.root,image=self.bill_photo,bd=0)
        lbl_image.place(x=700,y=110)
        self.show()

        # ================================================

    def show(self):
       del self.bill_list[:]
       self.sales_list.delete(0,END)

       for i in os.listdir("bill"):
          if i.split('.')[-1]=='txt':
             self.sales_list.insert(END,i)
             self.bill_list.append(i.split('.')[0])


    def get_data(self,ev):
       index_=self.sales_list.curselection()
       file_name=self.sales_list.get(index_) 
       print(file_name)   
       self.bill_area.delete('0',END)
       fp=open(f"bill/{file_name}","r")
       for i in fp:
            self.bill_area.insert(END,i)

       fp.close()   

    def search(self) :
       if self.var_invoice.get()=="":
          messagebox.showerror("Error","Invoice no should be required",parent=self.root)
       else:
          if self.var_invoice.get() in self.bill_list:
               fp=open(f"bill/{self.var_invoice.get()}.txt","r")
               self.bill_area.delete("0",END)
               for i in fp:
                   self.bill_area.insert(END,i)

               fp.close()  
          else:
             messagebox.showerror("Error","Invalid Invoice  N0.")     
             
    def clear(self):
       self.show()
       self.bill_area.delete('0',END)
              


       



if __name__=="__main__":
  root=Tk()
  
  obj=salesclass(root)
  root.mainloop()        