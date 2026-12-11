import os
import smtplib
import ssl

from templates.email_template import html_agro_price
from email.mime.text import MIMEText 
from dotenv import load_dotenv

load_dotenv()

def send_email (products):

    html= html_agro_price(products)

    email=os.getenv('EMAIL_USER')
    senha=os.getenv('EMAIL_PASSWORD')
    destinatario =os.getenv('EMAIL_TO')
    assunto = 'Agro Price Monitor'

    if not email or not senha or not destinatario:
        raise ValueError('Configure as variáveis no arquivo .env')
    msg = MIMEText(html, 'html','utf-8')

    msg['Subject'] =assunto
    msg['From'] = email
    msg['To'] =destinatario

    contexto= ssl.create_default_context()

    try:

    #abri o servidor do 'gmail' para enviar os email
        with smtplib.SMTP('smtp.gmail.com',587,timeout=10) as servidor:
            servidor.ehlo()
            servidor.starttls(context=contexto)
            servidor.ehlo()

            servidor.login(email,senha)

            servidor.send_message(msg)

        return f'Email enviado com sucesso'
    
    except smtplib.SMTPAuthenticationError as erro:
        raise RuntimeError(f'Falha na autenticação SMTP: {erro}') from erro

    except smtplib.SMTPConnectError as erro:
        raise RuntimeError(f'Falha na conexão SMTP: {erro}') from erro

    except smtplib.SMTPException as erro:
        raise RuntimeError(f'Erro no serviço SMTP: {erro}') from erro
