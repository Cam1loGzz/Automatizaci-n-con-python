import yagmail
import os
import pandas as pd
from pathlib import Path

def generate_file(filename,content):
    path = Path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path,"w") as file:
        file.write(content)
    return str(path)

            

sender=os.getenv('email')
password=os.getenv('password')
df=pd.read_csv("files/6_contacts.csv")
yag=yagmail.SMTP(user=sender,password=password)
for name,email,amount in zip(df["name"],df["email"],df["amount"]):
    attachments=generate_file(f"resultados/7/bill_{name}.txt",f"Debes:{amount}")
    receiver=email
    subject=f"Deuda pendiente {name}"
    contents=[f"""hola {name} debes pagar {amount}
        Te adjuntamos la boleta, saludos""",attachments]
    yag.send(to=receiver,subject=subject,contents=contents)
    print ("email sent")