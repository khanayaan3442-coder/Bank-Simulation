from tkinter import Tk,Label,Frame,Button,Entry,messagebox,simpledialog,filedialog
import time
import Tablecreator
import sqlite3
import Generator
import Emailhandler
from datetime import datetime
import re
from PIL import Image,ImageTk
import os



Tablecreator.create()

def update_time():
       curdate=time.strftime("%d-%b-%Y %r")
       date.configure(text=curdate)
       date.after(1000,update_time)

def forgot_screen():
       def back():
              frm.destroy()
              existuser_screen()

       def reset_clicks():
              e_acn.delete(0,"end")
              e_adhar.delete(0,"end")
              e_acn.focus()

       def send_otp():
              gen_otp=Generator.generate_otp()
              acn=e_acn.get()
              adhar=e_adhar.get()
              conobj=sqlite3.connect(database="mybank.sqlite")
              curobj=conobj.cursor()
              query='''select name,email,pass from accounts where acn=? and adhar=? '''
              curobj.execute(query,(acn,adhar))
              tup=curobj.fetchone()
              conobj.close()
              if tup==None:
                     messagebox.showerror("Forgot Password","Record not found")
              else:
                     Emailhandler.send_otp(tup[1],tup[0],gen_otp) 
                     user_otp=simpledialog.askinteger('Password Recovery',"Enter OTP")

                     if gen_otp==user_otp:
                            messagebox.showinfo("Password Recovery",f"Your Password={tup[2]}")
                     else:
                            messagebox.showerror("password Recovery","Invalid otp ")



       frm=Frame(root,highlightbackground="black",highlightcolor="black",highlightthickness=2)
       frm.configure(bg="pink")
       frm.place(relx=0,rely=.13,relwidth=1,relheight=.8)

       back_btn=Button(frm,text="Back",
                          font=("arial",20,"bold"),
                          fg="black",
                          bg="powder blue",
                          bd=5,
                          width=15,
                          activebackground="grey",
                          activeforeground="white",
                          command=back)
       back_btn.place(relx=0,rely=0)

       lbl_acn=Label(frm,text="Acn",width=7,font=("arial",20,"bold"),bg="purple",fg="white")
       lbl_acn.place(relx=.3,rely=.2)

       e_acn=Entry(frm,font=("arial",20,"bold"),bd=5)
       e_acn.place(relx=.4,rely=.2)
       e_acn.focus()


       lbl_adhar=Label(frm,text="Adhar",width=7,font=("arial",20,"bold"),bg="purple",fg="white")
       lbl_adhar.place(relx=.3,rely=.3)

       e_adhar=Entry(frm,font=("arial",20,"bold"),bd=5)
       e_adhar.place(relx=.4,rely=.3)
       

       otp_btn=Button(frm,text="Send OTP",
                          font=("arial",20,"bold"),
                          fg="black",
                          bg="powder blue",
                          bd=5,
                          width=10,
                          activebackground="grey",
                          activeforeground="white",
                          command=send_otp)
       otp_btn.place(relx=.35,rely=.45)

       reset_btn=Button(frm,text="Reset",
                          font=("arial",20,"bold"),
                          fg="black",
                          bg="powder blue",
                          bd=5,
                          width=10,
                          activebackground="grey",
                          activeforeground="white",command=reset_clicks)
       reset_btn.place(relx=.48,rely=.45)

def welcome_screen(acn=None):
       def logout_btn():
              frm.destroy()
              existuser_screen()

       def check_screen():
              ifrm=Frame(highlightbackground="black",highlightcolor="black",highlightthickness=2)
              ifrm.configure(bg="white")
              ifrm.place(relx=.2,rely=.2,relwidth=.7,relheight=.6)

              title_lbl=Label(ifrm,text="This is check screen details",
                             font=("arial",20,"bold"),bg="white",fg="purple")
              title_lbl.pack()

              conobj=sqlite3.connect(database="mybank.sqlite")
              curobj=conobj.cursor()
              query='''select acn,bal,adhar,email,opendate from accounts where acn=?'''
              curobj.execute(query,(acn,))
              tup=curobj.fetchone()
              conobj.close()

              details=f'''
Account No ={tup[0]}\n
Account Bal ={tup[1]}\n
Account Adhar ={tup[2]}\n
Account Email ={tup[3]}\n
Account Opedate ={tup[4]}
              '''

              lbl_details=Label(ifrm,text=details,bg='white',fg="purple",font=("arial",15,))
              lbl_details.place(relx=.2,rely=.2)

       def update_screen():

              def update_db():
                     name=e_name.get()
                     pwd=e_pass.get()
                     email=e_email.get()
                     mob=e_mob.get()

                     conobj=sqlite3.connect(database="mybank.sqlite")
                     curobj=conobj.cursor()
                     query='''update accounts set name=?,pass=?,email=?,mob=? where acn=?'''     
                     curobj.execute(query,(name,pwd,email,mob,acn))
                     conobj.commit()
                     conobj.close()
                     messagebox.showinfo("Update screen","Details updated succesfully")
                     welcome_screen(acn)


              conobj=sqlite3.connect(database="mybank.sqlite")
              curobj=conobj.cursor()
              query='''select name,pass,email,mob from accounts where acn=?'''
              curobj.execute(query,(acn,))
              tup=curobj.fetchone()
              conobj.close()

              
              ifrm=Frame(highlightbackground="black",highlightcolor="black",highlightthickness=2)
              ifrm.configure(bg="white")
              ifrm.place(relx=.2,rely=.2,relwidth=.7,relheight=.6)

              title_lbl=Label(ifrm,text="This is update screen details",
                             font=("arial",20,"bold"),bg="white",fg="purple")
              title_lbl.pack()

              lbl_name=Label(ifrm,text="🤵Name",width=7,font=("arial",20,"bold"),bg="purple",fg="white")
              lbl_name.place(relx=.15,rely=.2)

              e_name=Entry(ifrm,font=("arial",15,"bold"),bd=5)
              e_name.place(relx=.25,rely=.2)
              e_name.focus()



              lbl_pass=Label(ifrm,text="pass",width=7,font=("arial",20,"bold"),bg="purple",fg="white")
              lbl_pass.place(relx=.15,rely=.3)

              e_pass=Entry(ifrm,font=("arial",15,"bold"),bd=5)
              e_pass.place(relx=.25,rely=.3)



              lbl_email=Label(ifrm,text="Email",width=7,font=("arial",20,"bold"),bg="purple",fg="white")
              lbl_email.place(relx=.5,rely=.2)

              e_email=Entry(ifrm,font=("arial",15,"bold"),bd=5)
              e_email.place(relx=.65,rely=.2)



              lbl_mob=Label(ifrm,text="📞Mob",width=7,font=("arial",20,"bold"),bg="purple",fg="white")
              lbl_mob.place(relx=.5,rely=.3)

              e_mob=Entry(ifrm,font=("arial",15,"bold"),bd=5)
              e_mob.place(relx=.65,rely=.3)

              e_name.insert(0,tup[0])
              e_pass.insert(0,tup[1])
              e_email.insert(0,tup[2])
              e_mob.insert(0,tup[3])

              submit_btn=Button(ifrm,text="Submit",
                            font=("arial",20,"bold"),
                            fg="black",
                            bg="powder blue",
                            bd=5,
                            width=10,
                            activebackground="grey",
                            activeforeground="white",
                            command=update_db)
              submit_btn.place(relx=.4,rely=.43)



       def deposite_screen():

              def deposit_db():
                     amt=float(e_amt.get())
                     conobj=sqlite3.connect(database="mybank.sqlite")
                     curobj=conobj.cursor()
                     query='''update accounts set bal=bal+? where acn=?'''
                     curobj.execute(query,(amt,acn,))
                     conobj.commit()
                     conobj.close()
                     messagebox.showinfo("Deposit Screen",f"{amt} deposited successfully")
                     e_amt.delete(0,"end")
                     e_amt.focus()

              ifrm=Frame(highlightbackground="black",highlightcolor="black",highlightthickness=2)
              ifrm.configure(bg="white")
              ifrm.place(relx=.2,rely=.2,relwidth=.7,relheight=.6)

              title_lbl=Label(ifrm,text="This is deposite screen details",
                             font=("arial",20,"bold"),bg="white",fg="purple")
              title_lbl.pack()

              lbl_amt=Label(ifrm,text="Amount",width=7,font=("arial",20,"bold"),bg="purple",fg="white")
              lbl_amt.place(relx=.25,rely=.2)

              e_amt=Entry(ifrm,font=("arial",15,"bold"),bd=5)
              e_amt.place(relx=.38,rely=.2)
              e_amt.focus()

              submit_btn=Button(ifrm,text="Submit",
                            font=("arial",20,"bold"),
                            fg="black",
                            bg="powder blue",
                            bd=5,
                            width=10,
                            activebackground="grey",
                            activeforeground="white",
                            command=deposit_db)
              submit_btn.place(relx=.35,rely=.4)


       def withdraw_screen():

              def withdraw_db():
                     amt=float(e_amt.get())
                     conobj=sqlite3.connect(database="mybank.sqlite")
                     curobj=conobj.cursor()
                     query=''' select bal,email,name from accounts where acn=?'''
                     curobj.execute(query,(acn,))
                     tup=curobj.fetchone()
                     conobj.close()

                     if tup[0]>=amt:
                            gen_otp=Generator.generate_otp()
                            Emailhandler.send_otp_withdraw(tup[1],tup[2],gen_otp,amt)
                            user_otp=simpledialog.askinteger("Withdraw OTP","OTP")
                            if gen_otp==user_otp:
                                   conobj=sqlite3.connect(database="mybank.sqlite")
                                   curobj=conobj.cursor()
                                   query='''update accounts set bal=bal-? where acn=?'''
                                   curobj.execute(query,(amt,acn,))
                                   conobj.commit()
                                   conobj.close()
                                   messagebox.showinfo("Withdraw Screen",f"{amt} withdraw successfully")
                                   e_amt.delete(0,"end")
                                   e_amt.focus()
                            else:
                                   messagebox.showerror("Withdraw Screen","Invalid otp")
                                   submit_btn.configure(text="resend otp")
                     else:
                            messagebox.showwarning("Wwithdraw Screen",f"Insufficient Bal: {tup[0]}")



              ifrm=Frame(highlightbackground="black",highlightcolor="black",highlightthickness=2)
              ifrm.configure(bg="white")
              ifrm.place(relx=.2,rely=.2,relwidth=.7,relheight=.6)

              title_lbl=Label(ifrm,text="This is withdraw screen details",
                             font=("arial",20,"bold"),bg="white",fg="purple")
              title_lbl.pack()

              lbl_amt=Label(ifrm,text="Amount",width=7,font=("arial",20,"bold"),bg="purple",fg="white")
              lbl_amt.place(relx=.25,rely=.2)

              e_amt=Entry(ifrm,font=("arial",15,"bold"),bd=5)
              e_amt.place(relx=.38,rely=.2)
              e_amt.focus()

              opt_send_btn=Button(ifrm,text="Send otp",
                            font=("arial",20,"bold"),
                            fg="black",
                            bg="powder blue",
                            bd=5,
                            width=10,
                            activebackground="grey",
                            activeforeground="white",
                            command=withdraw_db)
              opt_send_btn.place(relx=.35,rely=.4)

       def trnsfr_screen():

              def transfer_db():
                     to_acn=int(e_to.get())
                     amt=float(e_amt.get())

                     conobj=sqlite3.connect(database="mybank.sqlite")
                     curobj=conobj.cursor()
                     query=''' select * from accounts where acn=?'''
                     curobj.execute(query,(to_acn,))
                     tup=curobj.fetchone()
                     conobj.close()

                     if tup==None:
                            messagebox.showerror("Transfer Screen","Invalid To ACN")
                            return


                     conobj=sqlite3.connect(database="mybank.sqlite")
                     curobj=conobj.cursor()
                     query=''' select bal,email,name from accounts where acn=?'''
                     curobj.execute(query,(acn,))
                     tup=curobj.fetchone()
                     conobj.close()

                     if tup[0]>=amt:
                            gen_otp=Generator.generate_otp()
                            Emailhandler.send_otp_transfer(tup[1],tup[2],gen_otp,amt,to_acn)
                            user_otp=simpledialog.askinteger("transfer OTP","OTP")
                            if gen_otp==user_otp:
                                   conobj=sqlite3.connect(database="mybank.sqlite")
                                   curobj=conobj.cursor()
                                   query1='''update accounts set bal=bal-? where acn=?'''
                                   query2='''update accounts set bal=bal+? where acn=?'''
                                   
                                   curobj.execute(query1,(amt,acn))
                                   curobj.execute(query2,(amt,to_acn))


                                   conobj.commit()
                                   conobj.close()
                                   messagebox.showinfo("transfer Screen",f"{amt} withdraw successfully")
                                   e_amt.delete(0,"end")
                                   e_to.delete(0,"end")
                                   e_amt.focus()
                            else:
                                   messagebox.showerror("transfer Screen","Invalid otp")
                                   opt_send_btn.configure(text="resend otp")
                     else:
                            messagebox.showwarning("transfer Screen",f"Insufficient Bal: {tup[0]}")

              ifrm=Frame(highlightbackground="black",highlightcolor="black",highlightthickness=2)
              ifrm.configure(bg="white")
              ifrm.place(relx=.2,rely=.2,relwidth=.7,relheight=.6)

              title_lbl=Label(ifrm,text="This is transfer screen details",
                             font=("arial",20,"bold"),bg="white",fg="purple")
              title_lbl.pack()

              lbl_amt=Label(ifrm,text="Amount",width=10,font=("arial",20,"bold"),bg="purple",fg="white")
              lbl_amt.place(relx=.25,rely=.3)

              e_amt=Entry(ifrm,font=("arial",15,"bold"),bd=5)
              e_amt.place(relx=.4,rely=.3)
              e_amt.focus()

              lbl_to=Label(ifrm,text="To account",width=10,font=("arial",20,"bold"),bg="purple",fg="white")
              lbl_to.place(relx=.25,rely=.4)

              e_to=Entry(ifrm,font=("arial",15,"bold"),bd=5)
              e_to.place(relx=.4,rely=.4)

              opt_send_btn=Button(ifrm,text="Transfer",
                            font=("arial",20,"bold"),
                            fg="black",
                            bg="powder blue",
                            bd=5,
                            width=10,
                            activebackground="grey",
                            activeforeground="white",
                            command=transfer_db)
              opt_send_btn.place(relx=.35,rely=.5)

       conobj=sqlite3.connect(database="mybank.sqlite")
       curobj=conobj.cursor()
       query='''select name from accounts where acn=?'''
       curobj.execute(query,(acn,))
       tup=curobj.fetchone()
       conobj.close()

       frm=Frame(root,highlightbackground="black",highlightcolor="black",highlightthickness=2)
       frm.configure(bg="pink")
       frm.place(relx=0,rely=.13,relwidth=1,relheight=.8)

       logout_btn=Button(frm,text="Logout",
                          font=("arial",20,"bold"),
                          fg="black",
                          bg="powder blue",
                          bd=5,
                          width=15,
                          activebackground="grey",
                          activeforeground="white",
                          command=logout_btn)
       logout_btn.place(relx=.88,rely=0)

       lbl_wel=Label(frm,text=f"Welcome,{tup[0]}",font=("arial",20,"bold"),bg="powder blue",fg="black")
       lbl_wel.place(relx=.02,rely=.0)


       def update_pic():
              name=filedialog.askopenfilename()
              os.rename(name,f"{acn}.jpg")
              img_profile=Image.open(f"{acn}.jpg").resize((280,185))
              imgtk_profile=ImageTk.PhotoImage(img_profile,master=root)

              lbl_img_profile=Label(frm,image=imgtk_profile)
              lbl_img_profile.place(relx=.001,rely=.05)
              lbl_img_profile.image=imgtk_profile

       if os.path.exists(f"{acn}.jpg"):
              img_profile=Image.open(f"{acn}.jpg").resize((280,185))
       else:
             img_profile=Image.open("default.jpg").resize((280,185))  

       imgtk_profile=ImageTk.PhotoImage(img_profile,master=root)

       lbl_img_profile=Label(frm,image=imgtk_profile)
       lbl_img_profile.place(relx=.001,rely=.05)
       lbl_img_profile.image=imgtk_profile



       pic_btn=Button(frm,text="update picture",
                          font=("arial",20,"bold"),
                          fg="black",
                          bg="powder blue",
                          bd=5,
                          width=15,
                          activebackground="grey",
                          activeforeground="white",
                          command=update_pic)
       pic_btn.place(relx=.001,rely=.3)
       
       check_btn=Button(frm,text="Check Details",
                          font=("arial",20,"bold"),
                          fg="black",
                          bg="powder blue",
                          bd=5,
                          width=15,
                          activebackground="grey",
                          activeforeground="white",
                          command=check_screen)
       check_btn.place(relx=.001,rely=.42)

       update_btn=Button(frm,text="Update details",
                          font=("arial",20,"bold"),
                          fg="black",
                          bg="powder blue",
                          bd=5,
                          width=15,
                          activebackground="grey",
                          activeforeground="white",
                          command=update_screen)
       update_btn.place(relx=.001,rely=.54)

       



       deposit_btn=Button(frm,text="Deposit Amount",
                          font=("arial",20,"bold"),
                          fg="black",
                          bg="green",
                          bd=5,
                          width=15,
                          activebackground="grey",
                          activeforeground="white",
                          command=deposite_screen)
       deposit_btn.place(relx=.001,rely=.66)

       withdraw_btn=Button(frm,text="Withdraw Amount",
                          font=("arial",20,"bold"),
                          fg="black",
                          bg="red",
                          bd=5,
                          width=15,
                          activebackground="grey",
                          activeforeground="white",
                          command=withdraw_screen)
       withdraw_btn.place(relx=.001,rely=.78)

       trnsfr_btn=Button(frm,text="Transfer amount",
                          font=("arial",20,"bold"),
                          fg="black",
                          bg="red",
                          bd=5,
                          width=15,
                          activebackground="grey",
                          activeforeground="white",
                          command=trnsfr_screen)
       trnsfr_btn.place(relx=.001,rely=.9)
      

def existuser_screen():
       def back():
              frm.destroy()
              main_screen()

       def fp_click():
              frm.destroy()
              forgot_screen()

       def reset_click():
              e_acn.delete(0,"end")
              e_pass.delete(0,"end")
              e_acn.focus()

       def submit_click():
              acn=e_acn.get()
              pwd=e_pass.get()

              conobj=sqlite3.connect(database="mybank.sqlite")
              curobj=conobj.cursor()
              query='''select * from accounts where acn=? and pass=? '''
              curobj.execute(query,(acn,pwd,))
              tup=curobj.fetchone()
              conobj.close()
              if tup==None:
                      messagebox.showerror("Login","Invalid credentials")
              else:
                     acn=tup[0]
                     frm.destroy()
                     welcome_screen(acn)

       frm=Frame(root,highlightbackground="black",highlightcolor="black",highlightthickness=2)
       frm.configure(bg="pink")
       frm.place(relx=0,rely=.13,relwidth=1,relheight=.8)

       back_btn=Button(frm,text="Back",
                          font=("arial",20,"bold"),
                          fg="black",
                          bg="powder blue",
                          bd=5,
                          width=15,
                          activebackground="grey",
                          activeforeground="white",
                          command=back)
       back_btn.place(relx=0,rely=0)

       lbl_acn=Label(frm,text="🤵Acn",width=7,font=("arial",20,"bold"),bg="purple",fg="white")
       lbl_acn.place(relx=.3,rely=.2)

       e_acn=Entry(frm,font=("arial",20,"bold"),bd=5)
       e_acn.place(relx=.4,rely=.2)
       e_acn.focus()


       lbl_pass=Label(frm,text="Pass",width=7,font=("arial",20,"bold"),bg="purple",fg="white")
       lbl_pass.place(relx=.3,rely=.3)

       e_pass=Entry(frm,font=("arial",20,"bold"),bd=5,show="*")
       e_pass.place(relx=.4,rely=.3)
       

       submit_btn=Button(frm,text="Submit",
                          font=("arial",20,"bold"),
                          fg="black",
                          bg="powder blue",
                          bd=5,
                          width=10,
                          activebackground="grey",
                          activeforeground="white",
                          command=submit_click)
       submit_btn.place(relx=.35,rely=.45)

       reset_btn=Button(frm,text="Reset",
                          font=("arial",20,"bold"),
                          fg="black",
                          bg="powder blue",
                          bd=5,
                          width=10,
                          activebackground="grey",
                          activeforeground="white",
                          command=reset_click)
       reset_btn.place(relx=.48,rely=.45)

       fp_btn=Button(frm,text="Forgot password",width=13,bg="powder blue",font=("arial",10,"bold"),bd=5,command=fp_click)
       fp_btn.place(relx=.5,rely=.36)



def newuser_screen():
       def back():
              frm.destroy()
              main_screen()

       def reset_clickss():
              e_name.delete(0,"end")
              e_adhar.delete(0,"end")
              e_mail.delete(0,"end")
              e_mob.delete(0,"end")
              e_name.focus()

       def createacn_db():
              name=e_name.get()
              email=e_mail.get()
              mob=e_mob.get()
              adhar=e_adhar.get()
              
              if len(name)==0 or len(email)==0 or len(mob)==0 or len(adhar)==0:
                     messagebox.showwarning("New user","Empty fields are not allowed")
                     return

              match=re.fullmatch(r"[a-zA-Z0-9_.]+@[a-zA-Z]+\.[a-zA-Z]+",email)
              if match==None:
                     messagebox.showwarning("New user","Invalid email")
                     return

              match=re.fullmatch("[6-9][0-9]{9}",mob)
              if match==None:
                     messagebox.showwarning("New user","Invalid mob")
                     return

              match=re.fullmatch("[0-9]{12}",adhar)
              if match==None:
                     messagebox.showwarning("New user","Invalid adhar")
                     return

              bal=0
              opendate=datetime.now()
              pwd=Generator.generate_pass()
              query='''insert into accounts values(?,?,?,?,?,?,?,?)'''
              conobj=sqlite3.connect(database="mybank.sqlite")
              curobj=conobj.cursor()
              curobj=conobj.cursor()
              curobj.execute(query,(None,name,pwd,mob,email,adhar,bal,opendate))
              conobj.commit()
              conobj.close()

              conobj=sqlite3.connect(database="mybank.sqlite")
              curobj=conobj.cursor()
              query='''select max(acn) from accounts
              '''
              curobj.execute(query)
              tup=curobj.fetchone()
              conobj.close()
              Emailhandler.send_credentials(email,name,tup[0],pwd)

              messagebox.showinfo("Account Creation","your account is opened \n  We have mailed your credentials to given email")






       frm=Frame(root,highlightbackground="black",highlightcolor="black",highlightthickness=2)
       frm.configure(bg="pink")
       frm.place(relx=0,rely=.13,relwidth=1,relheight=.8)

       back_btn=Button(frm,text="Back",
                          font=("arial",20,"bold"),
                          fg="black",
                          bg="powder blue",
                          bd=5,
                          width=15,
                          activebackground="grey",
                          activeforeground="white",
                          command=back)
       back_btn.place(relx=0,rely=0)

       lbl_name=Label(frm,text="🤵Name",width=7,font=("arial",20,"bold"),bg="purple",fg="white")
       lbl_name.place(relx=.2,rely=.2)

       e_name=Entry(frm,font=("arial",20,"bold"),bd=5)
       e_name.place(relx=.3,rely=.2)
       e_name.focus()



       lbl_email=Label(frm,text="Email",width=7,font=("arial",20,"bold"),bg="purple",fg="white")
       lbl_email.place(relx=.2,rely=.3)

       e_mail=Entry(frm,font=("arial",20,"bold"),bd=5)
       e_mail.place(relx=.3,rely=.3)



       lbl_adhar=Label(frm,text="Adhar",width=7,font=("arial",20,"bold"),bg="purple",fg="white")
       lbl_adhar.place(relx=.5,rely=.2)

       e_adhar=Entry(frm,font=("arial",20,"bold"),bd=5)
       e_adhar.place(relx=.6,rely=.2)



       lbl_mob=Label(frm,text="📞Mob",width=7,font=("arial",20,"bold"),bg="purple",fg="white")
       lbl_mob.place(relx=.5,rely=.3)

       e_mob=Entry(frm,font=("arial",20,"bold"),bd=5)
       e_mob.place(relx=.6,rely=.3)

       submit_btn=Button(frm,text="Submit",
                          font=("arial",20,"bold"),
                          fg="black",
                          bg="powder blue",
                          bd=5,
                          width=10,
                          activebackground="grey",
                          activeforeground="white",
                          command=createacn_db)
       submit_btn.place(relx=.35,rely=.4)

       reset_btn=Button(frm,text="Reset",
                          font=("arial",20,"bold"),
                          fg="black",
                          bg="powder blue",
                          bd=5,
                          width=10,
                          activebackground="grey",
                          activeforeground="white",
                          command=reset_clickss)
       reset_btn.place(relx=.48,rely=.4)







def main_screen():

       def newuser_click():
              frm.destroy()
              newuser_screen()

       def existuser_click():
              frm.destroy()
              existuser_screen()

       frm=Frame(root,highlightbackground="black",highlightcolor="black",highlightthickness=2)
       frm.configure(bg="pink")
       frm.place(relx=0,rely=.13,relwidth=1,relheight=.8)
 
       newuser_btn=Button(frm,text="New User\ncreate account",
                          font=("arial",20,"bold"),
                          fg="black",
                          bg="powder blue",
                          bd=5,
                          width=15,
                          activebackground="grey",
                          activeforeground="white",
                          command=newuser_screen)
       newuser_btn.place(relx=.32,rely=.3)

       Existuser_btn=Button(frm,text="Existing User \n Sign In",
                          font=("arial",20,"bold"),
                          fg="black",
                          bg="powder blue",
                          bd=5,
                          width=15,
                          activebackground="grey",
                          activeforeground="white",
                          command=existuser_click)
       Existuser_btn.place(relx=.5,rely=.3)



root=Tk()
root.state("zoomed")
root.resizable(width=False,height=False)
root.configure(bg="powder blue")

title=Label(root,text="Banking Simulation",
            font=("arial",50,"bold","underline"),bg="powder blue")
title.pack()

curdate=time.strftime("%d-%b-%Y %r")
date=Label(root,text=curdate,
           font=("arial",20,"bold"),bg="powder blue",fg="blue")

date.pack(pady=15)
update_time()

img=Image.open("logo.jpg").resize((200,133))
imgtk=ImageTk.PhotoImage(img,master=root)

lbl_img=Label(root,image=imgtk)
lbl_img.place(relx=0,rely=0)

img2=Image.open("logo2.jpg").resize((200,133))
imgtk2=ImageTk.PhotoImage(img2,master=root)

lbl_img2=Label(root,image=imgtk2)
lbl_img2.place(relx=.9,rely=0)




footer=Label(root,text="Developed by:Ak  \n📞 9999999999",
            font=("arial",20,"bold"),bg="powder blue")
footer.pack(side="bottom")

main_screen()





root.mainloop()
