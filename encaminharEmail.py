import smtplib#Conectar ao servidor de email
from email.mime.text import MIMEText#clasee para montar o conteudo

def enviar (produtos):
    #Cria uma tabela um html 
    html = '''
    <h2>Relatório de Produtos</h2>
    <table border="1" cellpadding="5" cellspacing="0">
    <tr>
    <th>Produto</th>
    <th>Preço</th>
    <th>Unidade</th>
    <th>Data</th>
    </tr>
    '''

    #Separa os produtos e insere no html
    for produto in produtos:
        html += f'''
    <tr>
        <td>{produto['nome']}</td>
        <td>{produto['valor']:.2f}</td>
        <td>{produto['unidade']}</td>
        <td>{produto['timestamp']}</td>
    </tr>
    '''

    html += '</table>'#Fecha o html aqui 

    email=''
    senha=''

    msg = MIMEText(html, "html")

    msg['Subject'] =''
    msg['From'] = email
    msg['To'] =''

    #abri o servidor do 'gmail' para enviar os email
    with smtplib.SMTP('smtp.gmail.com',587,timeout=10) as servidor:
        servidor.starttls()
        servidor.login(email,senha)
        servidor.send_message(msg)
    return f'Email enviado com sucesso'
