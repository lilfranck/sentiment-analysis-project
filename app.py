import streamlit as st
from backend.model import analyze_sentiment

# ---------------------------------------------------------
# Configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="Multilingual Sentiment Analysis",
    page_icon="💬",
    layout="centered"
)

# English is the default interface language.
if "language" not in st.session_state:
    st.session_state.language = "English"

if "user_text" not in st.session_state:
    st.session_state.user_text = ""

TRANSLATIONS = {
    "English": {
        "settings": "Settings",
        "selector_label": "Interface language",
        "page_title": "Multilingual Sentiment Analysis",
        "subtitle": "Understand the emotion behind your text with AI.",
        "language": "Interface language",
        "language_help": "Choose the language used for the application interface.",
        "intro": "Analyze text in English, French or Russian using a pretrained multilingual model.",
        "examples": "Try an example",
        "positive_example": "Positive example",
        "negative_example": "Negative example",
        "neutral_example": "Neutral example",
        "positive_text": "I really love this application!",
        "negative_text": "I am very disappointed with this product.",
        "neutral_text": "The meeting starts at 10 AM.",
        "input_label": "Enter your text",
        "placeholder": "Example: I really love this application!",
        "analyze": "Analyze sentiment",
        "clear": "Clear text",
        "empty_warning": "Please enter some text before starting the analysis.",
        "analyzing": "Analyzing your text...",
        "result": "Analysis result",
        "detected": "Detected sentiment",
        "positive": "Positive",
        "negative": "Negative",
        "neutral": "Neutral",
        "scores": "Confidence scores",
        "failed": "The analysis could not be completed.",
        "footer": "Academic project · Sentiment analysis with a pretrained multilingual model",
        "model_note": "The interface language does not affect the model's predictions.",
    },
    "Français": {
        "settings": "Paramètres",
        "selector_label": "Langue de l’interface",
        "page_title": "Analyse multilingue des sentiments",
        "subtitle": "Comprenez les émotions exprimées dans vos textes grâce à l'IA.",
        "language": "Langue de l'interface",
        "language_help": "Choisissez la langue utilisée dans l'interface de l'application.",
        "intro": "Analysez des textes en anglais, français ou russe avec un modèle multilingue pré-entraîné.",
        "examples": "Essayer un exemple",
        "positive_example": "Exemple positif",
        "negative_example": "Exemple négatif",
        "neutral_example": "Exemple neutre",
        "positive_text": "J'adore vraiment cette application !",
        "negative_text": "Je suis très déçu par ce produit.",
        "neutral_text": "La réunion commence à 10 heures.",
        "input_label": "Saisissez votre texte",
        "placeholder": "Exemple : J'adore vraiment cette application !",
        "analyze": "Analyser le sentiment",
        "clear": "Effacer le texte",
        "empty_warning": "Veuillez saisir un texte avant de lancer l'analyse.",
        "analyzing": "Analyse de votre texte en cours...",
        "result": "Résultat de l'analyse",
        "detected": "Sentiment détecté",
        "positive": "Positif",
        "negative": "Négatif",
        "neutral": "Neutre",
        "scores": "Scores de confiance",
        "failed": "L'analyse n'a pas pu être effectuée.",
        "footer": "Projet académique · Analyse des sentiments avec un modèle multilingue pré-entraîné",
        "model_note": "La langue de l'interface ne modifie pas les prédictions du modèle.",
    },
    "Русский": {
        "settings": "Настройки",
        "selector_label": "Язык интерфейса",
        "page_title": "Многоязычный анализ тональности текста",
        "subtitle": "Определяйте эмоциональную окраску текста с помощью ИИ.",
        "language": "Язык интерфейса",
        "language_help": "Выберите язык интерфейса приложения.",
        "intro": "Анализируйте тексты на английском, французском и русском языках с помощью предварительно обученной многоязычной модели.",
        "examples": "Попробуйте пример",
        "positive_example": "Положительный пример",
        "negative_example": "Отрицательный пример",
        "neutral_example": "Нейтральный пример",
        "positive_text": "Мне очень нравится это приложение!",
        "negative_text": "Я очень разочарован этим продуктом.",
        "neutral_text": "Совещание начинается в 10 часов утра.",
        "input_label": "Введите текст",
        "placeholder": "Например: Мне очень нравится это приложение!",
        "analyze": "Анализировать тональность",
        "clear": "Очистить текст",
        "empty_warning": "Пожалуйста, введите текст перед началом анализа.",
        "analyzing": "Выполняется анализ текста...",
        "result": "Результат анализа",
        "detected": "Определённая тональность",
        "positive": "Положительная",
        "negative": "Отрицательная",
        "neutral": "Нейтральная",
        "scores": "Оценки модели",
        "failed": "Не удалось выполнить анализ.",
        "footer": "Учебный проект · Анализ тональности с помощью предварительно обученной многоязычной модели",
        "model_note": "Язык интерфейса не влияет на прогнозы модели.",
    },
}

# ---------------------------------------------------------
# Interface styling
# ---------------------------------------------------------
st.markdown(
    """
    <style>
.stApp {
    background: linear-gradient(
        -45deg,
        #fe2e4b,
        #0f0e0e,
        #161316,
        #4b4a4b
    );
    background-size: 400% 400%;
    animation: softGradient 18s ease infinite;
}

@keyframes softGradient {
    0% {
        background-position: 0% 50%;
    }
    50% {
        background-position: 100% 50%;
    }
    100% {
        background-position: 0% 50%;
    }
}

@media (prefers-reduced-motion: reduce) {
    .stApp {
        animation: none;
    }
}
    .main .block-container {
        max-width: 900px;
        padding-top: 2.2rem;
        padding-bottom: 2rem;
    }
    .hero-card {
        padding: 1.5rem 1.6rem;
        border: 1px solid rgba(128, 128, 128, 0.22);
        border-radius: 20px;
        background: rgba(128, 128, 128, 0.055);
        margin-bottom: 1.2rem;
    }
    .hero-kicker {
        font-size: 0.82rem;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        font-weight: 700;
        opacity: 0.72;
        margin-bottom: 0.45rem;
    }
    div.stButton > button {
        border-radius: 12px;
        transition: all 160ms ease-in-out;
        min-height: 2.7rem;
    }
    div.stButton > button:hover {
        transform: translateY(-2px);
        border-color: #8b5cf6;
    }
    div[data-testid="stProgressBar"] > div > div {
        border-radius: 20px;
    }
    .result-card {
        padding: 1rem 1.2rem;
        border: 1px solid rgba(128, 128, 128, 0.22);
        border-radius: 16px;
        background: rgba(128, 128, 128, 0.055);
        margin: 0.5rem 0 1rem 0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# Language selector
# ---------------------------------------------------------
# Language selector

# Define translations before using them
t = TRANSLATIONS[st.session_state.language]
def clear_text():
    st.session_state.user_text = ""

with st.sidebar:
    st.markdown("### ⚙️ " + t["settings"])

    selected_language = st.selectbox(
        t["selector_label"],
        options=["English", "Français", "Русский"],
        index=["English", "Français", "Русский"].index(
            st.session_state.language
        ),
        help=t["language_help"],
    )

    st.session_state.language = selected_language

# Update translations after language selection
t = TRANSLATIONS[st.session_state.language]
# ---------------------------------------------------------
# Header
# ---------------------------------------------------------
st.markdown(
    f"""
    <div class="hero-card">
        <div class="hero-kicker">💬 AI · TEXT INTELLIGENCE</div>
        <h1 style="margin:0 0 0.45rem 0;">{t['page_title']}</h1>
        <p style="font-size:1.05rem; opacity:0.78; margin:0;">
            {t['subtitle']}
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.write(t["intro"])
st.caption("🌐 English · Français · Русский")
st.divider()

# ---------------------------------------------------------
# Example texts
# ---------------------------------------------------------
st.subheader(t["examples"])
example_columns = st.columns(3)

with example_columns[0]:
    if st.button(f"😊 {t['positive_example']}", use_container_width=True):
        st.session_state.user_text = t["positive_text"]

with example_columns[1]:
    if st.button(f"🙁 {t['negative_example']}", use_container_width=True):
        st.session_state.user_text = t["negative_text"]

with example_columns[2]:
    if st.button(f"😐 {t['neutral_example']}", use_container_width=True):
        st.session_state.user_text = t["neutral_text"]

# ---------------------------------------------------------
# Text input
# ---------------------------------------------------------
st.text_area(
    t["input_label"],
    placeholder=t["placeholder"],
    height=160,
    key="user_text",
)

button_col1, button_col2 = st.columns([3, 1])

with button_col1:
    analyze_clicked = st.button(
        f"✨ {t['analyze']}",
        type="primary",
        use_container_width=True,
    )

with button_col2:
    st.button(
        t["clear"],
        use_container_width=True,
        on_click=clear_text
    )
# ---------------------------------------------------------
# Sentiment analysis
# ---------------------------------------------------------
if analyze_clicked:
    text_to_analyze = st.session_state.user_text.strip()

    if not text_to_analyze:
        st.warning(t["empty_warning"])
    else:
        try:
            with st.spinner(t["analyzing"]):
                result = analyze_sentiment(text_to_analyze)

            sentiment = result["sentiment"].lower()
            sentiment_label = t.get(sentiment, sentiment.capitalize())

            st.divider()
            st.subheader(t["result"])

            if sentiment == "positive":
                st.success(f"😊 {t['detected']}: **{sentiment_label.upper()}**")
            elif sentiment == "negative":
                st.error(f"🙁 {t['detected']}: **{sentiment_label.upper()}**")
            else:
                st.info(f"😐 {t['detected']}: **{sentiment_label.upper()}**")

            st.subheader(t["scores"])

            # Display scores in a consistent order, with translated labels.
            score_order = {"positive": 0, "negative": 1, "neutral": 2}
            sorted_scores = sorted(
                result["scores"],
                key=lambda item: score_order.get(item["label"].lower(), 99),
            )

            for item in sorted_scores:
                label = item["label"].lower()
                translated_label = t.get(label, item["label"].capitalize())
                score = float(item["score"])
                st.write(f"**{translated_label} — {score * 100:.2f}%**")
                st.progress(max(0.0, min(score, 1.0)))

            st.caption(t["model_note"])

        except Exception as error:
            st.error(f"{t['failed']} ({error})")

# ---------------------------------------------------------
# Footer
# ---------------------------------------------------------
st.divider()
st.caption(t["footer"])
