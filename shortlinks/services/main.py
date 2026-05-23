import random
import string
from shortlinks.models.url_model import Url

def gerar_string(tamanho=8):
    caracteres = string.ascii_letters + string.digits
    existe = True
    while(existe):
        string_aleatoria = ''.join(random.choices(caracteres, k=tamanho))
        if not Url.query.filter_by(url_destino=string_aleatoria).one_or_none():
            existe = False
    
    return string_aleatoria