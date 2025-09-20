import requests
from bs4 import BeautifulSoup
import csv

# Загружаем страницу
url = 'https://www.nasa.gov/'
response = requests.get(url)

# Проверяем статус ответа
if response.status_code == 200:
    # Парсим HTML-код с помощью BeautifulSoup
    soup = BeautifulSoup(response.text, 'html.parser')

    # Извлекаем заголовки новостей
    news_headlines = soup.find_all('h3', class_='title')

    # Создаем CSV-файл и записываем заголовки
    with open('nasa_news.csv', mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['Заголовок новости'])  # Запись заголовков столбцов

        # Запись данных
        for headline in news_headlines:
            writer.writerow([headline.text.strip()])
else:
    print(f'Ошибка загрузки страницы: {response.status_code}')
