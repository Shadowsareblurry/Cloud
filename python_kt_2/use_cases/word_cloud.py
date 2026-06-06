import io
import base64
import platform
import os
from typing import Literal
from wordcloud import WordCloud
from ..core.tokenize import tokenize_text
from ..core.preprocess import clean_words, filter_stopwords


def word_cloud(text: str, preprocess_mode: Literal["basic", "stemming", "lemmatization"] = "stemming") -> str:
    tokens = tokenize_text(text)
    words = list(tokens["words"])
    words = clean_words(words)
    words = [w.lower() for w in words]
    words = filter_stopwords(words)

    if preprocess_mode in ("stemming", "lemmatization"):
        try:
            from nltk.stem.snowball import RussianStemmer
            stemmer = RussianStemmer()
            words = [stemmer.stem(w) for w in words]
        except ImportError:
            pass

    processed_text = " ".join(words)
    if not processed_text.strip():
        processed_text = "пустой текст"

    font = None
    system_name = platform.system()

    if system_name == "Windows":
        win_font = os.path.join(os.environ.get("SystemRoot", "C:\\Windows"), "Fonts", "arial.ttf")
        if os.path.exists(win_font):
            font = win_font
    elif system_name == "Darwin":
        mac_paths = [
            "/System/Library/Fonts/Supplemental/Arial.ttf",
            "/Library/Fonts/Arial.ttf",
            "/System/Library/Fonts/Cache/Arial.ttf"
        ]
        for path in mac_paths:
            if os.path.exists(path):
                font = path
                break

    wc = WordCloud(
        width=800,
        height=400,
        background_color="white",
        font_path=font,
        max_words=100,
        colormap="viridis"
    ).generate(processed_text)

    img = wc.to_image()
    img_buf = io.BytesIO()
    img.save(img_buf, format='PNG')
    img_base64 = base64.b64encode(img_buf.getvalue()).decode('utf-8')

    return img_base64