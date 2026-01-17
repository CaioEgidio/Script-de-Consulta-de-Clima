import requests
import pprint

api_key = "cd195f7ca2ce45169a9235351252812"

Base_URL = "http://api.weatherapi.com/v1/current.json"

parametros = {
    "key": api_key,
    "q": "Rio de Janeiro",
    "lang": "pt",
}

def clima():
    resposta = requests.get(Base_URL, params=parametros)
    if resposta.status_code == 200:
        dados_requsição = resposta.json()
        local = dados_requsição["location"]["name"]
        temp = dados_requsição["current"]["temp_c"]
        descrição = dados_requsição["current"]["condition"]["text"]
        umidade = dados_requsição["current"]["humidity"]
        return {
            "local": local,
            "temperatura": temp,
            "condição": descrição,
            "umidade": umidade
        }
    else:
        return f"erro na requisição: {resposta.status_code}"
    


pprint.pprint(clima())




