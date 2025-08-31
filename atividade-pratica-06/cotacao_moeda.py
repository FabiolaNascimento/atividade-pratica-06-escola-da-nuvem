import requests

moeda = input("Digite o código da moeda (ex: USD, EUR, GBP): ").upper()

url = f"https://economia.awesomeapi.com.br/json/last/{moeda}-BRL"
resposta = requests.get(url)

if resposta.status_code == 200:
    dados = resposta.json()
    chave = f"{moeda}BRL"
    
    if chave in dados:
        info = dados[chave]
        print("Cotação atual:")
        print(f"Moeda: {moeda}/BRL")
        print(f"Valor atual: R$ {info['bid']}")
        print(f"Máximo do dia: R$ {info['high']}")
        print(f"Mínimo do dia: R$ {info['low']}")
        print(f"Última atualização: {info['create_date']}")
    else:
        print("Moeda não encontrada!")
else:
    print("Erro ao acessar a API AwesomeAPI")
