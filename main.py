"""Entrada do servico de exemplo."""
from handlers.orders import create_order
from handlers.users import normalize_email
from utils.strings import slugify

# NOTE: 'requests' e 'pyyaml' estao no requirements mas nunca sao importados.
# 'leftpad' idem. Plantado para a checagem de dependencia nao usada.

def run():
    o = create_order({"id": 1, "items": [{"price": 10, "qty": 2}]})
    print(slugify("Pedido Novo"), normalize_email(" AB@X.COM "))
    return o
