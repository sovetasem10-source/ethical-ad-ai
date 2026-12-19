
import streamlit as st

st.set_page_config(
    page_title="Ethical Ad AI",
    page_icon="📢",
    layout="wide"
)

# -----------------------------
# HEADER
# -----------------------------

st.title("📢 Ethical Ad AI")
st.subheader("Your AI Assistant for Ethical Advertising")

st.write(
    "Жарнаманы талдаңыз, жаңа идеялар ойлап табыңыз "
    "және этикалық жарнамалық постер концепциясын жасаңыз."
)

st.divider()

# -----------------------------
# LANGUAGE
# -----------------------------

language = st.selectbox(
    "Тілді таңдаңыз / Choose language",
    ["Қазақша", "Русский", "English"]
)

# -----------------------------
# TRANSLATIONS
# -----------------------------

translations = {
    "Қазақша": {
        "analyze": "Жарнаманы талдау",
        "create": "Жаңа жарнама жасау",
        "text": "Жарнама мәтіні",
        "product": "Өнім немесе қызмет атауы",
        "audience": "Мақсатты аудитория",
        "industry": "Жарнама саласы",
        "goal": "Жарнаманың мақсаты",
        "analyze_button": "Талдау",
        "create_button": "Идея жасау",
        "ethical": "Этикалық жарнама нұсқасы",
        "result": "Талдау нәтижесі",
        "no_manipulation": "Белгілі манипуляция белгілері анықталған жоқ. Бұл жарнаманың толықтай этикалық екенін дәлелдемейді.",
        "detected": "Ықтимал манипуляция белгілері анықталды!",
        "empty": "Алдымен ақпарат енгізіңіз.",
        "idea": "Жарнамалық идея",
        "slogan": "Ұсынылатын слоган",
        "copy": "Жарнама мәтіні",
        "poster": "Постер дизайнының идеясы",
        "colors": "Түстер",
        "visual": "Визуалдық элементтер",
        "cta": "Әрекетке шақыру"
    },
    "Русский": {
        "analyze": "Анализ рекламы",
        "create": "Создать новую рекламу",
        "text": "Рекламный текст",
        "product": "Название продукта или услуги",
        "audience": "Целевая аудитория",
        "industry": "Сфера рекламы",
        "goal": "Цель рекламы",
        "analyze_button": "Анализировать",
        "create_button": "Сгенерировать идею",
        "ethical": "Этичная версия рекламы",
        "result": "Результат анализа",
        "no_manipulation": "Известные признаки манипуляции не обнаружены. Это не доказывает, что реклама полностью этична.",
        "detected": "Обнаружены возможные признаки манипуляции!",
        "empty": "Сначала заполните информацию.",
        "idea": "Рекламная идея",
        "slogan": "Предлагаемый слоган",
        "copy": "Рекламный текст",
        "poster": "Идея дизайна постера",
        "colors": "Цвета",
        "visual": "Визуальные элементы",
        "cta": "Призыв к действию"
    },
    "English": {
        "analyze": "Analyze advertisement",
        "create": "Create new advertisement",
        "text": "Advertising text",
        "product": "Product or service name",
        "audience": "Target audience",
        "industry": "Advertising industry",
        "goal": "Advertising goal",
        "analyze_button": "Analyze",
        "create_button": "Generate idea",
        "ethical": "Ethical advertising version",
        "result": "Analysis results",
        "no_manipulation": "No known manipulation patterns detected. This does not prove the advertisement is fully ethical.",
        "detected": "Potential manipulation patterns detected!",
        "empty": "Please enter the required information.",
        "idea": "Advertising idea",
        "slogan": "Suggested slogan",
        "copy": "Advertising text",
        "poster": "Poster design idea",
        "colors": "Colors",
        "visual": "Visual elements",
        "cta": "Call to action"
    }
}

t = translations[language]

# -----------------------------
# MANIPULATION ANALYZER
# -----------------------------

patterns = {
    "FOMO": [
        "мүмкіндікті жіберіп алма",
        "соңғы мүмкіндік",
        "қалып қойма",
        "үлгеріп қал",
        "не упусти возможность",
        "последний шанс",
        "не пропусти",
        "don't miss",
        "last chance",
        "miss out"
    ],

    "False Urgency": [
        "тек бүгін",
        "соңғы 2 сағат",
        "асығыңыз",
        "уақыт шектеулі",
        "только сегодня",
        "последние 2 часа",
        "торопитесь",
        "only today",
        "only 2 hours left",
        "hurry up"
    ],

    "Emotional Manipulation": [
        "өкініп қаласың",
        "бәрі сені мазақ етеді",
        "сен бұған лайық емессің",
        "ты пожалеешь",
        "над тобой будут смеяться",
        "you will regret",
        "everyone will laugh"
    ],

    "Unrealistic Promises": [
        "бір күнде мінсіз",
        "100% нәтиже",
        "бір аптада арықтайсыз",
        "бір күнде нәтиже",
        "кепілді түрде бай",
        "идеальная кожа за один день",
        "100% результат",
        "похудеете за неделю",
        "perfect skin in one day",
        "100% results",
        "lose weight in one week"
    ]
}

explanations = {
    "FOMO": {
        "Қазақша": "Мүмкіндікті жіберіп алу қорқынышы арқылы ықпал ету.",
        "Русский": "Воздействие через страх упустить возможность.",
        "English": "Influencing users through fear of missing out."
    },
    "False Urgency": {
        "Қазақша": "Уақыт тапшылығы арқылы асығыс шешім қабылдату. Шектеудің шынайылығын тексеру қажет.",
        "Русский": "Создание давления временем. Необходимо проверить реальность ограничения.",
        "English": "Creating time pressure. The deadline should be verified."
    },
    "Emotional Manipulation": {
        "Қазақша": "Адамның эмоциясын пайдалану арқылы шешіміне ықпал ету.",
        "Русский": "Воздействие на решение человека через эмоции.",
        "English": "Influencing decisions through emotional pressure."
    },
    "Unrealistic Promises": {
        "Қазақша": "Нақты дәлелсіз немесе шындыққа жанаспайтын нәтиже уәде ету.",
        "Русский": "Обещание результата, который может быть необоснованным.",
        "English": "Promising results that may be unsupported."
    }
}

def analyze_ad(text):
    text = text.lower()
    found = []

    for category, words in patterns.items():
        if any(word in text for word in words):
            found.append(category)

    return found

# -----------------------------
# TWO MAIN SECTIONS
# -----------------------------

tab1, tab2 = st.tabs([
    "🔍 " + t["analyze"],
    "💡 " + t["create"]
])

# -----------------------------
# TAB 1: ANALYSIS
# -----------------------------

with tab1:

    st.header("🔍 " + t["analyze"])

    ad_text = st.text_area(
        t["text"],
        placeholder="Мәтінді енгізіңіз...",
        key="analysis_text"
    )

    if st.button(t["analyze_button"], key="analyze_btn"):

        if ad_text.strip():

            results = analyze_ad(ad_text)

            st.subheader(t["result"])

            if results:

                st.warning(t["detected"])

                for result in results:
                    st.markdown("⚠️ **" + result + "**")
                    st.write(explanations[result][language])

                st.subheader(t["ethical"])

                alternatives = {
                    "Қазақша": "Өнімімізбен танысып, оның нақты артықшылықтары мен сипаттамаларын біліңіз. Өзіңізге қолайлы шешім қабылдаңыз.",
                    "Русский": "Познакомьтесь с нашим продуктом, изучите его реальные преимущества и характеристики. Выбирайте то, что подходит именно вам.",
                    "English": "Discover our product, explore its real benefits and features, and choose what works best for you."
                }

                st.success(alternatives[language])

            else:
                st.info(t["no_manipulation"])

        else:
            st.warning(t["empty"])

# -----------------------------
# TAB 2: IDEA GENERATOR
# -----------------------------

with tab2:

    st.header("💡 " + t["create"])

    product = st.text_input(t["product"])

    industry = st.selectbox(
        t["industry"],
        [
            "Косметика / Beauty",
            "Киім / Fashion",
            "Тағам / Food",
            "Білім / Education",
            "Технология / Technology",
            "Қызмет көрсету / Services"
        ]
    )

    audience = st.text_input(
        t["audience"],
        placeholder="Мысалы: студенттер, жастар, әйелдер..."
    )

    goal = st.selectbox(
        t["goal"],
        [
            "Өнімді таныстыру",
            "Сатылымды арттыру",
            "Брендті таныту",
            "Жаңа өнімді жарнамалау"
        ]
    )

    if st.button(t["create_button"]):

        if product.strip() and audience.strip():

            st.success("Жаңа жарнама концепциясы дайын!")

            st.subheader("💡 " + t["idea"])

            ideas = {
                "Косметика / Beauty": "Өнімнің шынайы артықшылықтарын көрсету арқылы табиғи сұлулықты қолдау.",
                "Киім / Fashion": "Күнделікті өмірге арналған стильді және ыңғайлы киім үлгілерін көрсету.",
                "Тағам / Food": "Өнімнің дәмін, сапасын және құрамын тартымды түрде таныстыру.",
                "Білім / Education": "Білім алу арқылы жаңа мүмкіндіктерге қол жеткізу идеясын көрсету.",
                "Технология / Technology": "Технологияның күнделікті өмірді қалай жеңілдететінін көрсету.",
                "Қызмет көрсету / Services": "Қызметтің нақты пайдасы мен клиентке беретін мүмкіндіктерін таныстыру."
            }

            slogans = {
                "Қазақша": f"{product} — таңдауыңызға сай мүмкіндік!",
                "Русский": f"{product} — выбор, который подходит именно вам!",
                "English": f"{product} — a choice that fits you!"
            }

            descriptions = {
                "Қазақша": f"{product} өнімін {audience} аудиториясына таныстырыңыз. Оның нақты ерекшеліктері мен артықшылықтарын көрсетіңіз.",
                "Русский": f"Представьте продукт {product} аудитории: {audience}. Расскажите о его реальных особенностях и преимуществах.",
                "English": f"Introduce {product} to {audience}. Highlight its real features and benefits."
            }

            st.markdown("### " + t["slogan"])
            st.write(slogans[language])

            st.markdown("### " + t["idea"])
            st.write(ideas[industry])

            st.markdown("### " + t["copy"])
            st.write(descriptions[language])

            st.markdown("### 🎨 " + t["poster"])
            st.write(
                "Постерде өнімнің сапалы суретін орналастырыңыз. "
                "Қысқа тақырып, анық мәтін және көзге жағымды композиция пайдаланыңыз."
            )

            st.markdown("### " + t["colors"])
            st.write("Ақ, ашық беж және өнімге сәйкес бір негізгі түс.")

            st.markdown("### " + t["visual"])
            st.write("Өнімнің суреті, қысқа тақырып және бос кеңістікті тиімді пайдалану.")

            st.markdown("### " + t["cta"])
            ctas = {
                "Қазақша": "Толығырақ танысыңыз!",
                "Русский": "Узнайте больше!",
                "English": "Discover more!"
            }
            st.write(ctas[language])

        else:
            st.warning(t["empty"])

# -----------------------------
# FOOTER
# -----------------------------

st.divider()

st.caption(
    "Ethical Ad AI | Responsible and Transparent Advertising"
)
