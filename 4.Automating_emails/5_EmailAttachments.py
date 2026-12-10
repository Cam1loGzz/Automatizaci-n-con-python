import yagmail
import os

sender=os.getenv("email")
password=os.getenv("password")
receiver="ejemplo@gmail.com"
subject="Correo con archivo"
contents=["Adjunto archivo, disfrutalo.",'files/5_text.txt']

yag=yagmail.SMTP(user=sender,password=password)
yag.send(to=receiver,subject=subject,contents=contents)
print("Correo enviado")