import requests
from bs4 import BeautifulSoup

url = "https://www.rbc.ru/"
r = requests.get(url)
r.encoding = "utf-8"  # Фиксируем кодировку, чтобы кириллица не ломалась

print("Status Code:", r.status_code)
print("Content-Type:", r.headers.get("Content-Type"))
print("-" * 40)

soup = BeautifulSoup(r.text, "html.parser")

# На главной странице РБК блок «Главное» лежит в элементах с классом news-line-title
main_news = soup.find_all(class_="news-line-title")

# Выводим заголовки новостей
for i, item in enumerate(main_news, 1):
  # Очищаем текст от лишних пробелов и переносов строк
  title = " ".join(item.get_text().split())
  print(f"{i}. {title}")



      



