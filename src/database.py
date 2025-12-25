import sqlite3
from datetime import datetime

### Змінні, через котрі ми будемо управляти БД

# Змінна, що відповідає з'єднання / файл з базою даних
connection = None
# Змінна для маніпуляцій з даними в БД
cursor = None

### Функція, котра створить БД якщо її немає
def start():
    global connection, cursor
    
    # Відкриваємо файл для роботи
    connection = sqlite3.connect('messages.db', check_same_thread=False)
    cursor = connection.cursor()
    
    # Створюємо таблицю SQL-запитом
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INT PRIMARY KEY,
            sender_username TEXT NOT NULL,
            message_text TEXT,
            send_time TEXT NOT NULL,
            type TEXT NOT NULL
        );
    ''')
    
    # Зберігти зміни та виконати всі команди
    connection.commit()
    print('Database created!')


### Зберігти дані про повідомлення бота
# username - логін відправника в телеграм
# message - текст повідомлення
# type - тип повідомлення (текст/войс/...)
# database.save_message('todayuser', 'ilovebanana', 'text')
def save_message(username, message, type):
    # поточний час
    time = datetime.now().strftime('%d.%m.%Y %H:%M:%S')

    # запит на вставку рядочку в табличку
    cursor.execute(f'''
        INSERT INTO messages(sender_username, message_text, send_time, type) 
        VALUES ('{username}', '{message}', '{time}', '{type}');
    ''')
    # зберігти зміни
    connection.commit()


### Отримати всі повідомлення вказаного користувача