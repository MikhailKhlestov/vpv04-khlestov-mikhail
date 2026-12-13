import requests

r = requests.get("https://rbc.ru/")

print("Status Code:", r.status_code)
print("Content-Type:", r.headers.get("Content-Type"))


      



