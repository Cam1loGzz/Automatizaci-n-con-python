import smtplib
import os

sender=os.getenv("emailO")
receiver="ejemplo@gmail.com"
password=os.getenv("passwordO")
message="""
\
Subject:Hola guaton

Estoy automatizando loco!
bendiciones y saludos
"""
server=smtplib.SMTP('smtp.office365.com',587)
server.starttls()
server.login(sender,password)
server.sendmail(sender,receiver,message)
server.quit()