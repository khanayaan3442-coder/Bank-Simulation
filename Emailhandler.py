import gmail
def send_credentials(email,name,acn,pwd):
     con=gmail.GMail("khanayaan3442@gmail.com","dfpp brgd clqb rrtz")
     body=f'''Hello {name},
     Welcome to our bank, here is your credentials 
     Account No = {acn}
     password = {pwd}
     
     Kindly change your password when you login first
     
     ABC Bank
     sector-16, Noida
'''
     msg=gmail.Message(to=email,subject="Your Credentials for operating Account",text=body)
     con.send(msg)


def send_otp(email,name,otp):
     con=gmail.GMail("khanayaan3442@gmail.com","dfpp brgd clqb rrtz" )
     body=f'''Hello {name},
     Welcome to our bank, here is your otp to recover password
    
    OTP={otp}
     
    
     
     ABC Bank
     sector-16, Noida
'''
     msg=gmail.Message(to=email,subject="OTP for password recovery",text=body)
     con.send(msg)

def send_otp_withdraw(email,name,otp,amt):
     con=gmail.GMail("khanayaan3442@gmail.com","dfpp brgd clqb rrtz" )
     body=f'''Hello {name},
     Welcome to our bank, here is your otp to withdraw {amt}
    
    OTP={otp}
     
    
     
     ABC Bank
     sector-16, Noida
'''
     msg=gmail.Message(to=email,subject="OTP for withdrawl",text=body)
     con.send(msg)

def send_otp_transfer(email,name,otp,amt,to_acn):
     con=gmail.GMail("khanayaan3442@gmail.com","dfpp brgd clqb rrtz" )
     body=f'''Hello {name},
     Welcome to our bank, here is your otp to transfer amount: {amt} to ACN "{to_acn}
    
    OTP={otp}
     
    
     
     ABC Bank
     sector-16, Noida
'''
     msg=gmail.Message(to=email,subject="OTP for transfer",text=body)
     con.send(msg)