from flask import Flask, render_template, request, flash, redirect, url_for
import json
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-here-12345'  # Нужно для flash-сообщений

# Главная страница
@app.route('/')
def home():
    return render_template('index.html')

# Страница "О нас"
@app.route('/about')
def about():
    return render_template('about.html')

# Страница обратной связи
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        # Получаем данные из формы
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']
        
        # Создаем словарь с сообщением
        new_message = {
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'name': name,
            'email': email,
            'message': message
        }
        
        # Читаем существующие сообщения (если файл есть)
        if os.path.exists('messages.json'):
            with open('messages.json', 'r', encoding='utf-8') as f:
                messages = json.load(f)
        else:
            messages = []
        
        # Добавляем новое сообщение
        messages.append(new_message)
        
        # Сохраняем все сообщения обратно в файл
        with open('messages.json', 'w', encoding='utf-8') as f:
            json.dump(messages, f, ensure_ascii=False, indent=2)
        
        # Показываем сообщение об успехе
        flash('Сообщение отправлено! Я скоро свяжусь с тобой.', 'success')
        return redirect(url_for('contact'))
    
    return render_template('contact.html')

# Секретная страница для просмотра сообщений (только для тебя!)
@app.route('/admin/messages')
def admin_messages():
    if os.path.exists('messages.json'):
        with open('messages.json', 'r', encoding='utf-8') as f:
            messages = json.load(f)
    else:
        messages = []
    
    # Создаем простую HTML страницу со списком сообщений
    html = '''
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Сообщения с сайта</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                margin: 20px;
                background-color: #f0f0f0;
            }
            h1 {
                color: #333;
                text-align: center;
            }
            .message {
                background-color: white;
                border-left: 4px solid #007bff;
                margin: 15px 0;
                padding: 15px;
                border-radius: 5px;
                box-shadow: 0 2px 5px rgba(0,0,0,0.1);
            }
            .date {
                color: #666;
                font-size: 12px;
                margin-bottom: 10px;
            }
            .name {
                font-weight: bold;
                color: #007bff;
            }
            .email {
                color: #28a745;
            }
            .message-text {
                margin-top: 10px;
                padding: 10px;
                background-color: #f8f9fa;
                border-radius: 5px;
            }
            hr {
                margin: 20px 0;
            }
        </style>
    </head>
    <body>
        <h1>📬 Сообщения с сайта</h1>
        <p>Всего сообщений: ''' + str(len(messages)) + '''</p>
        <hr>
    '''
    
    # Показываем сообщения в обратном порядке (сначала новые)
    for msg in reversed(messages):
        html += f'''
        <div class="message">
            <div class="date">📅 {msg['date']}</div>
            <div class="name">👤 Имя: {msg['name']}</div>
            <div class="email">📧 Email: {msg['email']}</div>
            <div class="message-text">💬 Сообщение:<br>{msg['message']}</div>
        </div>
        '''
    
    html += '''
    </body>
    </html>
    '''
    
    return html

if __name__ == '__main__':
    app.run(debug=True)