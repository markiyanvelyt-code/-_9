import requests

# URL, до якого ми звертаємося
url = "https://jsonplaceholder.typicode.com/posts/1"

try:
    # Відправляємо GET-запит (Request)
    response = requests.get(url)

    # Перевіряємо статус відповіді (200 означає OK)
    if response.status_code == 200:
        # Отримуємо дані з відповіді (Response) у форматі JSON
        data = response.json()
        print("Запит успішний!")
        print(f"Заголовок посту: {data['title']}")
    else:
        print(f"Помилка запиту. Статус-код: {response.status_code}")

except Exception as e:
    print(f"Сталася помилка при підключенні: {e}")