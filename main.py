import time

from services.email_service import send_email
from services.api_service import format_products
from services.price_monitor import alter_price


previous_prices=None

while True:

    try:
        products=format_products() 

        current_prices=[product[3] for product in products]

        if previous_prices is None or alter_price(previous_prices,current_prices):

            notification=send_email(products)
            print(notification)
            previous_prices=current_prices

    except (RuntimeError, ValueError) as erro:
        print(f'Erro no monitoramento: {erro}')
        print('Nova tentativa em 30 minutos.')

    time.sleep(1800)
