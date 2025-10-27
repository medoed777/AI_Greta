import requests


def http_get(url):
    """http клиент для get - запросов"""
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Ошибка при выполнении запроса: {e}")
        return None

if __name__ == "__main__":
    url = input("Введите URL: ")
    response_content = http_get(url)
    if response_content:
        print("Ответ от сервера:")
        print(response_content)
