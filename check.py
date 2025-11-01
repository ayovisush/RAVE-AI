import requests

API_KEY = "AIzaSyBQyTTCJeUqmshBXVoxX0VEbPYGE6RMr-o"
url = f"https://generativelanguage.googleapis.com/v1/models?key={API_KEY}"

print("🔍 Checking available models...")
response = requests.get(url)
data = response.json()

print(f"✅ Status: {response.status_code}")
print("\n📋 AVAILABLE MODELS:")
for model in data.get("models", []):
    name = model["name"]
    methods = model.get("supportedGenerationMethods", [])
    print(f"• {name}")
    if methods:
        print(f"  → Supports: {', '.join(methods)}")
    print()