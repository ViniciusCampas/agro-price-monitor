import requests#Fazer as requisições das API
import encaminharEmail
import time


def listarProdutos():
    
    try:
        #Importe da API do site da redação Agro 
        url=f'https://www.redacaoagro.com.br/api/cotacoes.php'
        reqst=requests.get(url,timeout=10)#Tem um tempo de empera para demora de retorno da API
    
        if reqst.status_code != 200:#Verifica se tem algum erro quando pega a API, caso tenha o status sera diferente de 200
            print(f'Problema com a API erro {reqst.status_code}: {reqst.reason} para url: {url}')
            exit()#Encerra o script 

    except requests.exceptions.RequestException as erro:#Capatura erra alem dos informados via HTTP
        print(f'Erro na conexão {erro}')
        exit()

    produtos=[]

    #Transformo a APi REST para ser lida no python como dict
    events=reqst.json()

    #for para selecionar o que eu quero do json, pegando apenas os produtos
    for key,value in events.items():
        if key == 'commodities':
            for keyProduto,valueProduto in value.items():
                produtos.append(valueProduto)
    return produtos

#Pega a lista e e salva em uma variavel
produtos=listarProdutos()
produtosValorAntigo=[]
for produto in produtos:
    produtosValorAntigo.append(produto['valor'])
notificacao=encaminharEmail.enviar(produtos)#Encaminha para o email
print(notificacao)

while True:
    produtos=listarProdutos()#Pega a lista novamente 
    produtosValorNovo=[]
    for produto in produtos:
        produtosValorNovo.append(produto['valor'])
    #Compara para ver se os valores mudaram, se mudou manda um email, se nao espera 30min para verificar novamente
    if produtosValorAntigo!=produtosValorNovo:
        notificacao=encaminharEmail.enviar(produtos)
        print(notificacao)
        produtosValorAntigo=produtosValorNovo
    time.sleep(1800)
    