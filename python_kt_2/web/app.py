from pathlib import Path
from flask import Flask, render_template, request
from .. import use_cases

app = Flask(__name__)

@app.get('/')
def index():
    return render_template('index.html')

@app.get('/stats')
def stats():
    return render_template('stats.html')

@app.post('/stats')
def stats_process():
    try:
        pos = request.form.get('pos') == 'on'
        text_file = request.files.get('file')

        if not text_file or text_file.filename == '':
            return render_template('stats.html', error="Пожалуйста, выберите файл")

        if not text_file.filename.endswith('.txt'):
            return render_template('stats.html', error="Пожалуйста, загрузите файл в формате .txt")

        destination = Path() / 'python_kt_2' / 'corpus' / text_file.filename
        destination.parent.mkdir(parents=True, exist_ok=True)
        text_file.save(destination)

        text = destination.read_text(encoding='utf-8')
        result = use_cases.stats(text, pos)

        return render_template('stats.html', result=result)

    except Exception as e:
        return render_template('stats.html', error=f"Ошибка при обработке: {str(e)}")

@app.get('/cloud')
def word_cloud_page():
    return render_template('wordcloud.html')

@app.post('/cloud')
def word_cloud_process():
    try:
        text_file = request.files.get('file')
        preprocess_mode = request.form.get('preprocess_mode', 'stemming')

        if not text_file or text_file.filename == '':
            return render_template('wordcloud.html', error="Пожалуйста, выберите файл")

        if not text_file.filename.endswith('.txt'):
            return render_template('wordcloud.html', error="Пожалуйста, загрузите файл в формате .txt")

        destination = Path() / 'python_kt_2' / 'corpus' / text_file.filename
        destination.parent.mkdir(parents=True, exist_ok=True)
        text_file.save(destination)

        text = destination.read_text(encoding='utf-8')
        cloud_image = use_cases.word_cloud(text, preprocess_mode)

        return render_template(
            'wordcloud.html',
            cloud_image=cloud_image,
            preprocess_mode=preprocess_mode
        )

    except Exception as e:
        return render_template('wordcloud.html', error=f"Ошибка при обработке: {str(e)}")