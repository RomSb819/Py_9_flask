import datetime

from flask import Flask

app = Flask(__name__)

@app.route('/')
def time_show_now():
    now = datetime.datetime.now()
    str_time = now.strftime("%Y-%m-%d %H:%M:%S")

    html = f"""
    <h1> Тестовый запуск </h1>
    <p> Сайт запущен в: {str_time}' </p>
    
    """


    return html

if __name__ == '__main__':
    app.run()