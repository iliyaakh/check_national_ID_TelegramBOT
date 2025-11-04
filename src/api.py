import requests

def get_code(code):
    url = f"https://api.codebazan.ir/codemelli/?code={code}"
    try:
        respoonse = requests.get(url)
        if respoonse.status_code != 200 :
            return'page not finde'
        else:
            respoonse = respoonse.json()
            result = respoonse['Result']
            return result
    except Exception as e:
        return None