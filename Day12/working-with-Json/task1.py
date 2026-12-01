import requests

def get_post_details(post):
    url = f"https://jsonplaceholder.typicode.com/posts/{post}"
    
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        return "Not Found"
    
result = get_post_details(9)
print(result)