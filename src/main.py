import ai
import os
import io
import speech
import telebot
import database
import soundfile as sf
from telebot import types
from datetime import datetime
from pathlib import Path

# Створити папку voices якщо вона не існує
if not os.path.exists('voices'):
    os.mkdir('voices')

# Створюємо/запускаємо базу даних
database.start()

# Змінна для управління телеграм ботом
bot = telebot.TeleBot('8574303721:AAFoLIof7nf7fwrQ6s3FptlJ63P9vsQVf1A')

# Реагувати на текстове повідомлення
@bot.message_handler(content_types=['text'])
def handle_text(message):
    # Кажемо що звертаємось до ШІ
    bot.reply_to(message, 'Звертаюсь до ШІ...')
    # Відповідь ШІ
    response = ai.ask(message.text)
    # Відправляємо клієнту відповідь ШІ
    bot.reply_to(message, response)
    
    database.save_message(message.from_user.username, message.text, 'ai_prompt')



# Реагувати на команду /start
@bot.message_handler(commands=['start'])
def handle_start(message):
    # "Клавіатура під кнопки"
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    # Додаємо кнопки в клавіатуру
    kb.add(
        types.KeyboardButton("/time"),
        types.KeyboardButton("/get"),
        types.KeyboardButton("/help")
    )
    # В базу даних зберігаємо запит
    database.save_message(message.from_user.username, message.text, 'command')
    # В консоль пишемо про вхідне повідомлення
    print('Start command from', message.from_user.username)
    # Відправляємо повідомлення з кнопками
    bot.send_message(message.chat.id, "Доброго дня! Оберіть команду:", reply_markup=kb)



# Реагувати на команду /time
@bot.message_handler(commands=['time'])
def handle_time(message):
    # В базу даних зберігаємо запит
    database.save_message(message.from_user.username, message.text, 'command')
    # В консоль пишемо про вхідне повідомлення
    print('Time command from', message.from_user.username)
    # Відповідаємо людині
    bot.reply_to(message, 'Поточний час: ' + datetime.now().strftime("%Y-%m-%d %H:%M:%S"))



# Реагувати на команду /time
@bot.message_handler(commands=['help'])
def handle_help(message):
    # В базу даних зберігаємо запит
    database.save_message(message.from_user.username, message.text, 'command')
    # В консоль пишемо про вхідне повідомлення
    print('Help command from', message.from_user.username)
    # Відповідаємо людині
    bot.reply_to(message, f'Доступні команди:\n/start - Почати\n/help - Допомога\n/time - Час\n/get - Отримати останні повідомлення')



# Реагувати на вхідні голосові повідомлення 
@bot.message_handler(content_types=['voice'])
def handle_voice(message):
    # Інформація про голосове повідомлення
    info = bot.get_file(message.voice.file_id)
    # завантажуємо файл на наш комп'ютер
    file = bot.download_file(info.file_path)
    
    file_name = f'{message.from_user.username}_{datetime.now().strftime("%Y%m%d%H%M%S")}.wav'
    
    if not os.path.exists(Path('voices') / message.from_user_username):
        os.mkdir(Path('voices') / message.from_user_username)
    
    # вхідне голосове розбираємо на байтики щоб потім зібрати їх у wav file
    local_file = io.BytesIO(file)
    local_file.name = 'input.ogg'
    # читаємо байтики файлу, витягуємо дані та бітрейт
    data, rate = sf.read(local_file)
    # пишемо .wav файл на диск
    sf.write(Path('voices') / message.from_user_username / file_name, data, rate)
    
    # Конвертуємо голосовий .wav файл у текст
    wav_text = speech.wav_to_text(Path('voices') / message.from_user_username / file_name)
    bot.reply_to(message, f'Розпізнаний текст: {wav_text} \nЗвертаюсь до ШІ...')
    
    # Надсилаємо запит в ШІ та відповідь надсилаємо користувачу
    bot.reply_to(message, f'Відповідь ШІ: \n{ai.ask(wav_text)}')


# Запуск бота
bot.polling()