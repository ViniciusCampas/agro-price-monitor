# Agro Price Monitor
 
Sistema em Python que monitora automaticamente os preços de produtos agropecuários
por meio de uma API REST e envia um **e-mail com o relatório** sempre que algum preço muda.
 
---
 
## Funcionalidades
 
- Consumo de API REST de cotações agrícolas
- Tratamento de erros HTTP, de conexão, de timeout e de JSON inválido
- Detecção de alterações de preço entre uma consulta e a seguinte
- Envio automático de e-mail em HTML com tabela de produtos (SMTP do Gmail, com STARTTLS)
- Execução contínua, com uma consulta a cada 30 minutos
- Falhas temporárias não derrubam o programa: o erro é exibido e uma nova tentativa acontece
- Credenciais protegidas em variáveis de ambiente (`.env`)
 
---
 
## Tecnologias utilizadas
 
- Python 3.10+
- [Requests](https://pypi.org/project/requests/) — consulta à API
- [python-dotenv](https://pypi.org/project/python-dotenv/) — leitura do `.env`
- `smtplib`, `ssl` e `email` (biblioteca padrão) — envio do e-mail
 
Fonte dos dados: API de preços agrícolas do [Painel Commodities](https://painelcommodities.com.br).
 
---
 
## Como funciona
 
1. `main.py` entra em um loop e chama a API de cotações (`api_service.py`).
2. A resposta JSON é validada e convertida em uma lista com nome, unidade, data da semana
   e preço médio no Brasil de cada produto.
3. `price_monitor.py` compara os preços atuais com os da consulta anterior.
4. Na primeira execução, ou quando houver diferença, `email_service.py` monta o relatório
   (`email_template.py`) e envia o e-mail.
5. Se ocorrer algum erro (API fora do ar, falha de SMTP etc.), a mensagem é exibida e uma
   nova tentativa acontece em 30 minutos. Como o envio falhou, os preços anteriores
   **não** são atualizados, então o e-mail é tentado de novo.
 
---
 
## Estrutura do projeto
 
```bash
agro-price-monitor/
├── services/
│   ├── api_service.py      # Consulta e formata os dados da API
│   ├── email_service.py    # Envio do e-mail via SMTP
│   └── price_monitor.py    # Compara preços anteriores e atuais
├── templates/
│   └── email_template.py   # Gera o HTML do relatório
├── main.py                 # Loop principal de monitoramento
├── requirements.txt
├── .env.example            # Modelo das variáveis de ambiente
└── .gitignore
```
 
---
 
## Como executar
 
### 1. Clone o repositório
 
```bash
git clone https://github.com/ViniciusCampas/agro-price-monitor.git
cd agro-price-monitor
```
 
### 2. Crie e ative o ambiente virtual
 
```bash
python -m venv venv
 
# Windows
venv\Scripts\activate
 
# Linux/macOS
source venv/bin/activate
```
 
### 3. Instale as dependências
 
```bash
pip install -r requirements.txt
```
 
### 4. Configure as variáveis de ambiente
 
Copie o arquivo de exemplo e preencha com seus dados:
 
```bash
cp .env.example .env      # Windows (cmd): copy .env.example .env
```
 
| Variável | Descrição |
|---|---|
| `EMAIL_USER` | Conta Gmail que **envia** o relatório |
| `EMAIL_PASSWORD` | **Senha de app** dessa conta (não é a senha normal) |
| `EMAIL_TO` | E-mail que **recebe** o relatório |
 
```env
EMAIL_USER=seu_email@gmail.com
EMAIL_PASSWORD=sua_senha_de_app
EMAIL_TO=email_de_destino@exemplo.com
```
 
> **Senha de app:** na sua conta Google, ative a verificação em duas etapas e depois
> crie uma senha de app. Use essa senha no `EMAIL_PASSWORD`.
> **Nunca envie o arquivo `.env` ao GitHub** (ele já está no `.gitignore`).
 
### 5. Execute
 
```bash
python main.py
```
 
A aplicação ficará rodando e verificando os preços a cada 30 minutos.
Para encerrar, use `Ctrl + C`.
 
---
 
## O e-mail enviado
 
O relatório é uma tabela HTML com as colunas **Produto**, **Preço** (R$), **Unidade** e **Data**
(semana de referência da cotação).
 
---
 
## Exemplo de saída
 
```text
Email enviado com sucesso
Erro no monitoramento: Tempo limite da requisição excedido.
Nova tentativa em 30 minutos.
```
 
---
 
## Limitações conhecidas
 
- O último preço fica só na memória: ao reiniciar o programa, um novo e-mail é enviado.
- O intervalo (30 minutos) e o destinatário são fixos no código e no `.env`.
- Os dados dependem de uma API de terceiros; se o formato da resposta mudar, o programa precisa ser ajustado.
 
---
 
## Possíveis melhorias
 
- Registrar logs em arquivo com o módulo `logging`
- Informar no e-mail quais produtos mudaram e a variação percentual
- Permitir configurar o intervalo de consulta pelo `.env`
- Guardar o último preço em arquivo para não reenviar e-mail ao reiniciar
- Rodar em segundo plano (agendador do sistema ou Docker)
- Adicionar testes automatizados
 
---
 
## Autor
 
**Vinicius Camparini Siqueira**
[GitHub](https://github.com/ViniciusCampas) · [LinkedIn](https://linkedin.com/in/viniciuscamparini)
 