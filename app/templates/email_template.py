def html_agro_price (produtos):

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

    for produto in produtos:
        html += f'''
    <tr>
        <td>{produto[0]}</td>
        <td>R$ {produto[3]:.2f}</td>
        <td>{produto[1]}</td>
        <td>{produto[2]}</td>
    </tr>
    '''

    html += '</table>'

    return html
