import yagmail
import os
import pandas as pd
sender=os.getenv('email')
password=os.getenv('password')
df=pd.read_csv("files/6_contacts.csv")
yag=yagmail.SMTP(user=sender,password=password)
for name,email,amount,filepath in zip(df["name"],df["email"],df["amount"],df["filepath"]):
    receiver=email
    subject=f"Deuda pendiente {name}"
    contents=[f"""hola {name} debes pagar {amount}
        Te adjuntamos la boleta, saludos""",f"files/{filepath}"]
    yag.send(to=receiver,subject=subject,contents=contents)
    print ("email sent")