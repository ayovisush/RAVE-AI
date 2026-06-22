import requests

API_KEY = "Add your api key"
url = f"https://generativelanguage.googleapis.com/v1beta2/models?key={API_KEY}"

response = requests.get(url)
print(response.json())
