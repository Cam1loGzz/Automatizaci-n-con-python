
import yagmail
import os
import time
from datetime import datetime as dt

sender=os.getenv('email')
receiver='c@gmail.com'
subject="Probando enviar correos"
contents="""
Este es el correo de pruba chiquillos
"""
password=os.getenv('password')
enviar=True
yag=yagmail.SMTP(user=sender,password=password)
while enviar:
    tiempo=time.localtime()
    if dt.now().hour== 0 and dt.now().minute==13:
        yag=yagmail.SMTP(user=sender,password=password)
        yag.send(to=receiver,subject=subject,contents=contents)
        print("enviado")
        time.sleep(60)
    
    
    
