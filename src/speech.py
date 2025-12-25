import speech_recognition as sr

# Перетворити .wav аудіофайл у текст
def wav_to_text(file, lang='uk-UA'):
    # Розпізнаватор тексту
    r = sr.Recognizer()
    # Відкриваємо файл як аудіофайл, і зберігаємо в змінну s
    with sr.AudioFile(file) as s:
        # Витягуємо "сирі" дані з аудіофайлу в зміну data
        data = r.record(s)
        # Через гугл сконвертувати дані у текст і повернути
        return r.recognize_google(data, language=lang)