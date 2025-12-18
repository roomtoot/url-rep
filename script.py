from flask import Flask, request, render_template
import requests

app = Flask(__name__)

# Укажите правильный API_URL и ключ
API_KEY = 'YOUR_REALE_API_KEY'
API_URL = 'https://ваш_сервис/api/get_sms'  # замените на реальный адрес вашего API

@app.route('/', methods=['GET', 'POST'])
def index():
    messages = []
    if request.method == 'POST':
        response = requests.get(API_URL, headers={'Authorization': f'Bearer {API_KEY}'})
        if response.ok:
            data = response.json()
            # Предполагается, что API возвращает список сообщений
            # в формате: [{'sender': '...', 'text': '...'}, ...]
            messages = data.get('messages', [])
        else:
            print('Ошибка API:', response.status_code)
    return render_template('index.html', messages=messages)

if __name__ == '__main__':
    app.run(debug=True)