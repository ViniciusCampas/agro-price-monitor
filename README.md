# Agro Price Monitor

Sistema desenvolvido em Python para monitoramento automatizado de preços de produtos agropecuários através de uma API REST.

A aplicação realiza consultas periódicas, identifica alterações nos preços dos produtos e envia notificações automáticas por e-mail quando mudanças são detectadas.

---

## Funcionalidades

- Consumo de API REST
- Tratamento de erros HTTP
- Monitoramento automático de preços
- Comparação de dados JSON
- Envio automático de e-mails
- Execução periódica a cada 30 minutos

---

## Tecnologias utilizadas

- Python
- Requests
- smtplib
- JSON
- API REST

---

## Como funciona

1. A aplicação realiza uma requisição para a API de cotações agrícolas
2. Os dados são tratados e convertidos para JSON
3. O sistema compara os preços atuais com os anteriores
4. Caso exista alteração, um e-mail é enviado automaticamente
5. O processo é repetido a cada 30 minutos

---

## Estrutura do projeto

```bash
src/
├── main.py
└── encaminharEmail.py
```
