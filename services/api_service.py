import requests#Fazer as requisições das API

from datetime import datetime


def fornat_date (date):
    return datetime.strptime(date,'%Y-%m-%d').strftime('%d/%m/%Y')

def get_API():
    
    try:
        url='https://painelcommodities.com.br/api/v1/precos-agricolas.json'
        reqst=requests.get(url,timeout=10)#Tempo de empera 
        reqst.raise_for_status()

    except requests.exceptions.Timeout as erro:
        raise RuntimeError (f'Tempo limite da requisição excedido.') from erro
    
    except requests.exceptions.ConnectionError as erro:
        raise RuntimeError (f'Problemas de conexão.') from erro
    
    except requests.exceptions.HTTPError as erro:
        raise RuntimeError (f'Respostas HTTP de erro. {erro}')from erro
    
    except requests.exceptions.RequestException as erro:
        raise RuntimeError(f'Erro na conexão {erro}')from erro
    
    
    return reqst
  

def format_products():

    reqst=get_API()

    try:
        events= reqst.json()

    except requests.exceptions.JSONDecodeError as erro:
        raise ValueError ('A API não retornou um JSON valido') from erro

    if not events.get('dados'):
        raise ValueError('A API não tem os resultados desejados') 
    
    for key, value in events.items():
        if key == 'dados':
            products=[(valueProduto['nome'], 
                    valueProduto['unidade'], 
                    fornat_date(valueProduto['semana']), 
                    valueProduto['media_brasil']) 
                    for keyProduto,valueProduto in value.items()]
    return products
