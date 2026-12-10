import yagmail
import os

sender=os.getenv('email')
receiver='ejemplo@gmail.com'
subject="Probando enviar correos"
contents="""
Este es el correo de pruba chiquillos
"""
password=os.getenv('password')
yag=yagmail.SMTP(user=sender,password=password)
yag.send(to=receiver,subject=subject,contents=contents)
print ("email sent")