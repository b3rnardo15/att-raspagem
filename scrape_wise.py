import requests
from bs4 import BeautifulSoup

url = "https://wise.com/br/currency-converter/euro-hoje"

def get_exchange_rate():
    try:
        response = requests.get(url)
        response.raise_for_status()  # Levanta um HTTPError para respostas de erro (4xx ou 5xx)
        soup = BeautifulSoup(response.text, 'html.parser')

        # Vamos tentar encontrar o elemento que contém '1 EUR = X BRL'
        exchange_rate_element = soup.find(text=lambda text: text and '1 EUR =' in text and 'BRL' in text)

        if exchange_rate_element:
            # O texto encontrado pode ser parte de uma string maior, então precisamos extrair o número.
            rate_text = exchange_rate_element.strip()
            # Exemplo: '1 EUR = 6,3431 BRL'
            # Extrai o número entre '1 EUR = ' e ' BRL'
            start_index = rate_text.find('1 EUR = ') + len('1 EUR = ')
            end_index = rate_text.find(' BRL')
            if start_index != -1 and end_index != -1:
                rate = rate_text[start_index:end_index].replace(',', '.')
                return float(rate)
            else:
                print("Não foi possível analisar a taxa de câmbio a partir do texto.")
                return None
        else:
            print("Elemento da taxa de câmbio não encontrado.")
            return None

    except requests.exceptions.RequestException as e:
        print(f"Erro durante a requisição HTTP: {e}")
        return None
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")
        return None

if __name__ == "__main__":
    rate = get_exchange_rate()
    if rate:
        print(f"A taxa de câmbio atual de 1 Euro para Real Brasileiro é: {rate:.4f} BRL")
    else:
        print("Não foi possível obter a taxa de câmbio.")