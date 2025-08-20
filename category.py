from tkinter import*
# from PIL import Image,ImageTk #pip install pillow
from tkinter import ttk,messagebox
import sqlite3
class categoryclass:
    def __init__(self,root) :
        self.root=root
        self.root.config(bg="white")
        self.root.geometry("1075x475+200+130")

        #    top title 
        self.root.title("Inventory Management System | Develop by Zain Group")
        self.root.focus_force()

        # ========Variables=======

        self.var_cat_id=StringVar()
        self.var_name=StringVar()




        # ==================title==============
        lbl_title=Label(self.root,text="Manage Product Category ",bg="darkblue",fg="white",font=("goudy old style",20,"bold"),bd=3,relief=RIDGE).pack(side=TOP,fill=X,padx=10,pady=20)
        
        lbl_name=Label(self.root,text="Enter Category Name",bg="white",font=("goudy old style",30,"bold")).place(x=50,y=100)
        txt_name=Entry(self.root,textvariable=self.var_name,bg="lightyellow",font=("goudy old style",18,"bold")).place(x=50,y=170,width=300)


        btn_add=Button(self.root,text="ADD",command=self.add,bg="#4caf50",font=("goudy old style",15,"bold"),fg="white",cursor="hand2").place(x=360,y=170,width=150,height=30)

        btn_delete=Button(self.root,command=self.delete,text="Delete",bg="red",font=("goudy old style",15,"bold"),fg="white",cursor="hand2").place(x=520,y=170,width=150,height=30)


         # ======= Category Details =======
        cat_framee=Frame(self.root,bd=3,relief=RIDGE)
        cat_framee.place(x=700,y=100,width=380,height=100)

        Scrolly=Scrollbar(cat_framee,orient=VERTICAL)
        Scrollx=Scrollbar(cat_framee,orient=HORIZONTAL)


        self.category_table=ttk.Treeview(cat_framee,columns=("cid","name",),yscrollcommand=Scrolly.set,xscrollcommand=Scrollx.set)
        Scrollx.pack(side=BOTTOM,fill=X)
        Scrolly.pack(side=RIGHT,fill=Y)

        Scrollx.config(command=self.category_table.xview)
        Scrolly.config(command=self.category_table.yview)

        
        self.category_table.heading("cid",text="C ID")
        self.category_table.heading("name",text="Name")
       
        
        
        self.category_table["show"]="headings"

        self.category_table.column("cid",width=90)
        self.category_table.column("name",width=100)
       
       

        self.category_table.pack(fill=BOTH,expand=1)
        self.category_table.bind("<ButtonRelease-1>",self.get_data)


        # ========images======
        self.im1=Image.open("photos/category2.png")
        self.im1=self.im1.resize((500,225))
        self.im1=ImageTk.PhotoImage(self.im1)

        self.lbl_im1=Label(self.root,image=self.im1,bd=2,relief=RAISED)
        self.lbl_im1.place(x=50,y=220)


        self.im2=Image.open("photos/category1.png")
        self.im2=self.im2.resize((475,225))
        self.im2=ImageTk.PhotoImage(self.im2)

        self.lbl_im2=Label(self.root,image=self.im2,bd=2,relief=RAISED)
        self.lbl_im2.place(x=580,y=220)

        self.show()


# =============functions==========
    def add(self):
       con=sqlite3.connect(database=r"ims.db")
       cur=con.cursor()

       try:
          if self.var_name.get()=="" :
             messagebox.showerror("Error","Category Must be Required",parent=self.root)
          else:
             cur.execute("Select * from category where name=?",(self.var_name.get(),))
             row=cur.fetchone()
             if row != None:
                 messagebox.showerror("Error","Category  already present,try different",parent=self.root)
             else:
                cur.execute("Insert into category(  name  ) values(?)",(
                         self.var_name.get(),
                          
                          

                ))

                con.commit()
                messagebox.showinfo("Success","Category Added Successfully",parent=self.root)
                self.show()
    
       except Exception as ex:
          messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)   

    def show(self):
       con=sqlite3.connect(database=r"ims.db")
       cur=con.cursor()

       try:
          cur.execute(" select *  from category")
          rows=cur.fetchall()
          self.category_table.delete(*self.category_table.get_children(),)

          for row in rows:
             self.category_table.insert('',END,values=row)

       except Exception as ex:
          messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)


    def get_data(self,ev):
       f=self.category_table.focus()
       content=(self.category_table.item(f)) 
       row=content['values']
      #  print(row)  

       self.var_cat_id.set(row[0]),
       self.var_name.set(row[1]),

    def delete(self):
       con=sqlite3.connect(database=r"ims.db")
       cur=con.cursor()

       try:
          if self.var_cat_id.get()=="" :
             messagebox.showerror("Error","Please select category  from list ",parent=self.root)
          else:
             cur.execute("Select * from category where cid=?",(self.var_cat_id.get(),))
             row=cur.fetchone()
             if row == None:
                 messagebox.showerror("Error","Error,please try again",parent=self.root)
             else:
                
                op=messagebox.askyesno("Confirm","Do you really want to delete?",parent=self.root)
                if op==True:
                   cur.execute("delete from category where cid=?",(self.var_cat_id.get(),))
                   con.commit()
                   messagebox.showinfo("Delete","Category Deleted Successfully",parent=self.root)
                   self.show()
                   self.var_cat_id.set("")
                   self.var_name.set("")

          

       except Exception as ex:
          messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)

       
                      







if __name__=="__main__":
  root=Tk()
  # root.geometry("1300x700")
  obj=categoryclass(root)
  root.mainloop()