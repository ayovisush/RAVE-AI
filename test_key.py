import requests

API_KEY = "AIzaSyBQyTTCJeUqmshBXVoxX0VEbPYGE6RMr-o"
url = f"https://generativelanguage.googleapis.com/v1beta2/models?key={API_KEY}"

response = requests.get(url)
print(response.json())
