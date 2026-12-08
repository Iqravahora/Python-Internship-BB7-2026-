import requests

url = "https://httpbin.org/headers"


headers = {
    "User-Agent": "MyStudyBot/1.0"
}

# GET 
response = requests.get(url, headers=headers)

# JSON 
data = response.json()

print("Server received our User-Agent:")
print(data["headers"]["User-Agent"])