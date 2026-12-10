
import yagmail
import os
import time

sender=os.getenv('email')
receiver='ejemplo@gmail.com'
subject="Probando enviar correos"
contents="""
Este es el correo de pruba chiquillos
"""
password=os.getenv('password')
enviar=True
yag=yagmail.SMTP(user=sender,password=password)
while enviar:
    yag.send(to=receiver,subject=subject,contents=contents)
    print("Correo enviado") 
    time.sleep(60) 
