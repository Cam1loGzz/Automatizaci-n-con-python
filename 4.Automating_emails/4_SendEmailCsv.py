import yagmail
import os
import pandas as pd
sender=os.getenv('email')
contents="""
Este es el correo de pruba chiquillos
"""
password=os.getenv('password')
df=pd.read_csv("files/contacts.csv")
for name,email in zip(df["name"],df["email"]):
    receiver=email
    subject=f"Hola {name}"
    yag=yagmail.SMTP(user=sender,password=password)
    yag.send(to=receiver,subject=subject,contents=contents)
    print ("email sent")
