import streamlit as st  # type: ignore[import-not-found]
from html import escape

# ==========================================================
# VOZLIBRE | Psicología, creatividad, exploración y expresión
# ==========================================================

st.set_page_config(
    page_title="VozLibre",
    page_icon="🌷",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------- IMÁGENES -----------------------------
IMAGES = {
    "hero": "https://images.unsplash.com/photo-1470252649378-9c29740c9fa8?auto=format&fit=crop&w=1800&q=85",
    "flowers": "https://images.unsplash.com/photo-1490750967868-88aa4486c946?auto=format&fit=crop&w=1200&q=85",
    "ocean": "https://images.unsplash.com/photo-1500375592092-40eb2168fd21?auto=format&fit=crop&w=1200&q=85",
    "art": "https://images.unsplash.com/photo-1513364776144-60967b0f800f?auto=format&fit=crop&w=1200&q=85",
    "book": "https://images.unsplash.com/photo-1455390582262-044cdead277a?auto=format&fit=crop&w=1200&q=85",
    "forest": "https://images.unsplash.com/photo-1448375240586-882707db888b?auto=format&fit=crop&w=1200&q=85",
    "sky": "https://images.unsplash.com/photo-1502082553048-f009c37129b9?auto=format&fit=crop&w=1200&q=85",
    "desk": "https://images.unsplash.com/photo-1497366754035-f200968a6e72?auto=format&fit=crop&w=1200&q=85",
}

# --------------------- ESTILO -------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

:root {
    --ink: #34483E;
    --muted: #63776C;
    --paper: #FBF8F3;
    --white: #FFFDFB;
    --lav: #E8DCEF;
    --pink: #F2DCE4;
    --sage: #DCE9DF;
    --mint: #D9EFEA;
    --blue: #DCEAF1;
    --peach: #F5DFD3;
    --yellow: #F5E9C9;
    --purple: #8B719E;
}

.stApp {
    background: var(--paper);
    color: var(--ink);
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

h1, h2, h3, h4 {
    font-family: 'Playfair Display', serif !important;
    color: var(--ink) !important;
}

p, li {
    color: var(--muted);
    line-height: 1.75;
}

[data-testid="stSidebar"] {
    display: none;
}

[data-testid="stHeader"] {
    background: rgba(251,248,243,.8);
}

.block-container {
    max-width: 1400px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

/* LOGO */

.vl-logo {
    text-align: center;
    font-family: 'Playfair Display', serif;
    font-size: 3.2rem;
    font-weight: 700;
    color: var(--ink);
}

.vl-subtitle {
    text-align: center;
    color: var(--purple);
    text-transform: uppercase;
    letter-spacing: 3px;
    font-size: .8rem;
    font-weight: 700;
}

/* NAVIGATION */

.vl-nav {
    background: linear-gradient(110deg, #E8DCEF, #DCE9DF, #F2DCE4);
    border: 1px solid #E3D8E5;
    border-radius: 25px;
    padding: 1.2rem;
    margin-top: 1.2rem;
    margin-bottom: 1.5rem;
}

div[data-testid="stHorizontalBlock"] div[data-testid="stButton"] button {
    border-radius: 16px;
    min-height: 3.2rem;
    background: rgba(255,253,251,.95);
    color: #43584B;
    border: 1px solid #D6D7D8;
    font-weight: 700;
    transition: .2s;
    white-space: normal;
}

div[data-testid="stHorizontalBlock"] div[data-testid="stButton"] button:hover {
    background: #DCE9DF;
    border-color: #A7C1AD;
    transform: translateY(-2px);
}

/* HERO */

.vl-hero {
    background-image:
        linear-gradient(100deg, rgba(251,248,243,.97) 5%,
        rgba(251,248,243,.85) 50%,
        rgba(251,248,243,.15) 100%),
        url('""" + IMAGES["hero"] + """');
    background-position: center;
    background-size: cover;
    border-radius: 30px;
    padding: 3.2rem;
    min-height: 430px;
    border: 1px solid #E6DDD4;
}

.vl-hero h1 {
    font-size: clamp(2.4rem, 5vw, 4.5rem) !important;
    line-height: 1.1;
    max-width: 800px;
}

.vl-hero p {
    max-width: 720px;
    font-size: 1.08rem;
}

.vl-kicker {
    text-transform: uppercase;
    letter-spacing: 2px;
    font-size: .78rem;
    font-weight: 800;
    color: var(--purple);
}

/* CARDS */

.vl-card {
    padding: 1.5rem;
    border-radius: 25px;
    border: 1px solid rgba(70,90,78,.13);
    min-height: 200px;
    margin-bottom: .6rem;
    box-shadow: 0 8px 22px rgba(56,74,63,.045);
}

.vl-card h3 {
    font-size: 1.5rem;
    margin-top: .4rem;
}

.vl-card p {
    line-height: 1.65;
}

.lav { background: var(--lav); }
.pink { background: var(--pink); }
.sage { background: var(--sage); }
.mint { background: var(--mint); }
.blue { background: var(--blue); }
.peach { background: var(--peach); }
.yellow { background: var(--yellow); }

.vl-paper {
    background: var(--white);
    border: 1px solid #E7DFD7;
    border-radius: 25px;
    padding: 1.6rem;
    box-shadow: 0 8px 22px rgba(60,76,64,.045);
}

.vl-band {
    background: linear-gradient(110deg, #E8DCEF, #F2DCE4, #DCE9DF, #F5E9C9);
    border-radius: 23px;
    padding: 1.5rem;
    text-align: center;
    border: 1px solid #E3D8DF;
    font-weight: 700;
    color: var(--ink);
}

.vl-quote {
    font-family: 'Playfair Display', serif;
    font-size: 1.45rem;
    color: #6E5A80;
    line-height: 1.6;
}

.vl-divider {
    height: 1px;
    background: #E4DDD4;
    margin: 2rem 0;
}

.vl-footer {
    text-align: center;
    padding: 3rem 1rem 1rem;
    color: #7C8B80;
}

.vl-author {
    text-align: center;
    border-radius: 26px;
    padding: 2rem 1rem;
    border: 1px solid #DDD4E5;
    background: linear-gradient(140deg, #E8DCEF, #DCE9DF);
}

img {
    border-radius: 25px;
}

[data-testid="stExpander"] {
    border: 1px solid #E2D8E5;
    border-radius: 17px;
    background: #FFFDFB;
}

[data-testid="stForm"] {
    background: #FFFDFB;
    border: 1px solid #E7DFD7;
    border-radius: 22px;
    padding: 1.2rem;
}

.stTextInput input, .stTextArea textarea {
    border-radius: 13px;
}

</style>
""", unsafe_allow_html=True)

# -------------------- TEMAS PSICOLÓGICOS -------------------

TOPICS = [
    {
        "name": "Las emociones",
        "icon": "🌦️",
        "color": "pink",
        "description": "Explora cómo las emociones forman parte de nuestras experiencias y cómo podemos reconocerlas.",
        "content": "Las emociones son respuestas complejas que incluyen experiencias subjetivas, cambios fisiológicos y expresiones. No son buenas o malas por sí mismas. Reconocerlas puede ayudarnos a comprender lo que vivimos.",
        "sources": [
            ("American Psychological Association (APA) — Emotions", "https://www.apa.org/topics/emotions"),
            ("APA Dictionary — Emotion", "https://dictionary.apa.org/emotion")
        ]
    },
    {
        "name": "Autoconocimiento",
        "icon": "🪞",
        "color": "lav",
        "description": "Descubre tus valores, intereses, fortalezas y formas de interpretar el mundo.",
        "content": "El autoconocimiento consiste en explorar nuestros pensamientos, emociones, valores, necesidades y comportamientos. Es un proceso continuo que cambia con las experiencias.",
        "sources": [
            ("APA Dictionary — Self-awareness", "https://dictionary.apa.org/self-awareness"),
            ("Stanford University — Fostering Self-Reflection", "https://teachingcommons.stanford.edu/teaching-guides/fostering-student-reflection"),
            ("Annual Reviews — Developing Self-Awareness", "https://www.annualreviews.org/content/journals/10.1146/annurev-orgpsych-031413-091316")
        ]
    },
    {
        "name": "Relaciones",
        "icon": "🫶",
        "color": "peach",
        "description": "Aprende sobre vínculos, comunicación, respeto y límites.",
        "content": "Las relaciones involucran comunicación, confianza, acuerdos, respeto y diferentes formas de conexión. Comprender estos elementos ayuda a explorar los vínculos humanos.",
        "sources": [
            ("Love is Respect — ¿Qué significa exactamente decir que una relación es sana?", "https://www.loveisrespect.org/es/healthy-relationships/"),
            ("Love is Respect — Relaciones sanas", "https://www.loveisrespect.org/es/everyone/healthy-relationships/"),
            ("Love is Respect — Cómo establecer límites", "https://www.loveisrespect.org/es/healthy-relationships/boundaries/")
        ]
    },
    {
        "name": "Estrés",
        "icon": "🌱",
        "color": "sage",
        "description": "Comprende las respuestas al estrés y los procesos de adaptación.",
        "content": "El estrés es una respuesta ante demandas o situaciones percibidas como desafiantes. Su intensidad y experiencia dependen de diferentes factores personales y ambientales.",
        "sources": [
            ("American Psychological Association — Stress", "https://www.apa.org/topics/stress"),
            ("APA Dictionary — Stress", "https://dictionary.apa.org/stress")
        ]
    },
    {
        "name": "Procesos cognitivos",
        "icon": "💭",
        "color": "blue",
        "description": "Explora memoria, percepción, atención, lenguaje y aprendizaje.",
        "content": "Los procesos cognitivos permiten adquirir, procesar, almacenar y utilizar información. Incluyen atención, percepción, memoria, razonamiento, lenguaje y aprendizaje.",
        "sources": [
            ("Indiana University — Cognitive Psychology", "https://psych.indiana.edu/research/cognitive-psychology.html"),
            ("University of California — Cognitive Psychology Overview", "https://psychology.ucla.edu/")
        ]
    },
    {
        "name": "Bienestar",
        "icon": "☀️",
        "color": "yellow",
        "description": "Descubre diferentes dimensiones del bienestar y los hábitos cotidianos.",
        "content": "El bienestar involucra dimensiones físicas, psicológicas, sociales y ambientales. No existe una única fórmula para alcanzarlo y las necesidades pueden variar.",
        "sources": [
            ("Organización Mundial de la Salud — Health and Well-Being", "https://www.who.int/data/gho/data/major-themes/health-and-well-being"),
            ("OMS — Promoting Well-being", "https://www.who.int/teams/mental-health-and-substance-use/promotion-mental-health")
        ]
    },
    {
        "name": "Psicología social",
        "icon": "👥",
        "color": "mint",
        "description": "Descubre cómo los grupos, las personas y el entorno influyen en la conducta.",
        "content": "La psicología social estudia cómo la presencia real, imaginada o simbólica de otras personas influye en nuestros pensamientos, emociones y comportamientos.",
        "sources": [
            ("University of Florida — About Social Psychology", "https://psych.ufl.edu/"),
            ("University of Surrey — What is Social Psychology?", "https://www.surrey.ac.uk/")
        ]
    },
    {
        "name": "Motivación",
        "icon": "🧭",
        "color": "lav",
        "description": "Explora las metas, los intereses y los procesos que orientan nuestras acciones.",
        "content": "La motivación comprende procesos que orientan, activan y sostienen conductas. Puede relacionarse con necesidades, expectativas, valores y circunstancias.",
        "sources": [
            ("OpenStax — 10.1 Motivation", "https://openstax.org/books/psychology-2e/pages/10-1-motivation"),
            ("Frontiers in Psychology — Self-Determination Theory", "https://www.frontiersin.org/journals/psychology")
        ]
    }
]

# ---------------------- ARTÍCULOS ---------------------------

ARTICLES = [
    {
        "title": "Las emociones: información, no instrucciones",
        "category": "Bienestar emocional",
        "image": IMAGES["ocean"],
        "intro": "Las emociones pueden ayudarnos a comprender nuestras experiencias, pero no determinan automáticamente qué debemos hacer.",
        "paragraphs": [
            "Reconocer una emoción es un primer paso para observar nuestra experiencia con mayor claridad.",
            "Una misma situación puede provocar emociones distintas en diferentes personas. El contexto, las experiencias previas y las interpretaciones influyen.",
            "Identificar lo que sentimos no significa actuar de inmediato. Podemos hacer una pausa, considerar nuestras opciones y buscar apoyo cuando lo necesitemos."
        ],
        "sources": [
            ("Test de autoestima online - Escala de Rosenberg (Psicología y Mente)", "https://psicologiaymente.com/psicologia/test-de-autoestima-online-escala-de-rosenberg-resultado-orientativo"),
            ("Ansiedad de alto funcionamiento (Psicología y Mente)", "https://psicologiaymente.com/psicologia/ansiedad-de-alto-funcionamiento")
        ]
    },
    {
        "title": "Autoconocimiento: un proceso, no una meta",
        "category": "Autoconocimiento",
        "image": IMAGES["flowers"],
        "intro": "Conocernos implica curiosidad, reflexión y apertura a cambiar nuestras perspectivas.",
        "paragraphs": [
            "El autoconocimiento no significa tener respuestas definitivas sobre quiénes somos.",
            "Podemos explorarlo mediante preguntas, observación de experiencias, conversaciones y actividades creativas.",
            "Nuestros intereses, valores y necesidades pueden evolucionar. Revisarlos con amabilidad es parte del proceso."
        ],
        "sources": [
            ("Todo bajo control, menos la calma (Psicología y Mente)", "https://psicologiaymente.com/coach/todo-bajo-control-menos-la-calma"),
            ("Síntomas de ansiedad en mujeres (Psicología y Mente)", "https://psicologiaymente.com/psicologia/sintomas-ansiedad-en-mujeres")
        ]
    },
    {
        "title": "Comunicación y límites respetuosos",
        "category": "Relaciones",
        "image": IMAGES["sky"],
        "intro": "Comunicar necesidades y límites puede ayudar a construir relaciones más claras y respetuosas.",
        "paragraphs": [
            "Los límites expresan qué necesitamos, qué podemos aceptar y cómo cuidamos nuestras relaciones.",
            "Una comunicación clara puede incluir describir una situación, expresar cómo nos afecta y plantear una petición concreta.",
            "Los límites no controlan las decisiones de otras personas; orientan nuestras propias decisiones y acuerdos."
        ],
        "sources": [
            ("Terapia somática: cómo funciona, ejercicios y evidencia (Psicología y Mente)", "https://psicologiaymente.com/psicologia/terapia-somatica-como-funciona-ejercicios-y-evidencia")
        ]
    },
    {
        "title": "¿Qué estudia la psicología?",
        "category": "Introducción",
        "image": IMAGES["book"],
        "intro": "La psicología es una disciplina científica que estudia la conducta y diversos procesos mentales.",
        "paragraphs": [
            "La psicología utiliza diferentes métodos para investigar procesos como percepción, aprendizaje, memoria, emoción, desarrollo y relaciones sociales.",
            "Existen diversas áreas y perspectivas; no se reduce a terapia o a interpretar la personalidad.",
            "La evidencia, el contexto y el pensamiento crítico son importantes al leer información psicológica."
        ],
        "sources": [
            ("Nicotina y salud mental: efectos en ansiedad y estado de ánimo (Psicología y Mente)", "https://psicologiaymente.com/drogas/nicotina-y-salud-mental-efectos-en-ansiedad-y-estado-de-animo"),
            ("¿Jugar Grand Theft Auto nos hace más violentos en la vida real? (Psicología y Mente)", "https://psicologiaymente.com/psicologia/jugar-grand-theft-auto-nos-hace-mas-violentos-en-vida-real")
        ]
    }
]

# ----------------------- RECURSOS ---------------------------

RESOURCES = [
    ("Pausa de observación", "Observa los sonidos, colores, formas y texturas de tu entorno. No necesitas cambiar nada.", "🌿", "sage"),
    ("Registro de ideas", "Anota una situación, qué pensaste, qué emoción identificaste y qué podría ayudarte.", "📓", "lav"),
    ("Red de apoyo", "Identifica personas de confianza, espacios seguros y servicios profesionales a los que podrías acudir.", "🫂", "pink"),
    ("Actividad creativa", "Dibuja, escribe, fotografía o crea algo sin necesidad de que sea perfecto o de compartirlo.", "🎨", "peach"),
    ("Organizar una pausa", "Considera una actividad breve y realista que pueda acompañar tu día.", "☁️", "blue"),
    ("Información confiable", "Consulta instituciones, profesionales y fuentes científicas.", "🔎", "yellow"),
]

# ----------------------- ACTIVIDADES ------------------------

ACTIVITIES = [
    ("Paleta de mi día", "Elige tres colores que representen aspectos de tu día. Escribe o piensa qué significa cada color para ti.", "🎨", "pink"),
    ("Mapa de curiosidades", "Anota tres cosas que te gustaría aprender sobre ti, el mundo o la psicología.", "🗺️", "mint"),
    ("Carta de reconocimiento", "Escribe una carta para reconocer algo que hayas aprendido, intentado o disfrutado recientemente.", "✉️", "peach"),
    ("Mi paisaje de calma", "Describe, dibuja o imagina un lugar, real o ficticio, que asocies con tranquilidad o comodidad.", "🌄", "blue"),
    ("Pequeñas conexiones", "Piensa en actividades, personas, espacios o rutinas que te hacen sentir acompañado y respetado.", "🫶", "sage"),
    ("Pregunta curiosa", "Elige un tema psicológico y escribe una pregunta que te gustaría investigar.", "💡", "yellow"),
]

# ----------------------- NAVEGACIÓN ------------------------

PAGES = [
    "Inicio",
    "Explora la psicología",
    "Artículos",
    "Recursos de apoyo",
    "Actividades",
    "Espacio de expresión",
    "Sobre VozLibre"
]

ICONS = ["🏡", "🧠", "📖", "🌿", "✨", "🎨", "🌷"]

if "page" not in st.session_state:
    st.session_state.page = "Inicio"

st.markdown(
    '<div class="vl-logo">VozLibre © 🌷</div>'
    '<div class="vl-subtitle">Marco Legal · Aprender · Explorar · Expresar</div>',
    unsafe_allow_html=True
)

# Navegación centrada horizontalmente hasta arriba
nav_left, nav_center, nav_right = st.columns([1, 12, 1])

with nav_center:
    st.markdown('<div class="vl-nav">', unsafe_allow_html=True)
    navcols = st.columns(7, gap="small")

    for col, label, icon in zip(navcols, PAGES, ICONS):
        with col:
            if st.button(
                f"{icon} {label}",
                key=f"nav_{label}",
                use_container_width=True
            ):
                st.session_state.page = label
                st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

page = st.session_state.page

st.markdown('<div class="vl-divider"></div>', unsafe_allow_html=True)

# ==========================================================
# 1. INICIO
# ==========================================================

if page == "Inicio":

    st.markdown("""
    <div class="vl-hero">
        <div class="vl-kicker">Un espacio para explorar, sin prisa</div>
        <h1>Lo que sientes,<br>también merece un espacio.</h1>
        <p>
        Explora la psicología, descubre ideas, conoce recursos y encuentra
        formas creativas de expresarte. Aprende a tu ritmo, con curiosidad
        y respeto.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.markdown("""
    <div class="vl-band">
    🌱 Conócete &nbsp; · &nbsp; 💭 Explora &nbsp; · &nbsp;
    🎨 Exprésate &nbsp; · &nbsp; 🫶 Conecta
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.markdown('<div class="vl-kicker">Descubre VozLibre</div>', unsafe_allow_html=True)
    st.markdown("## Encuentra tu punto de partida")

    entries = [
        ("🧠", "Explora la psicología", "Conceptos, ideas y temas que despiertan curiosidad.", "Explora la psicología", "lav"),
        ("📖", "Lee y descubre", "Artículos para comprender diferentes perspectivas.", "Artículos", "peach"),
        ("🌿", "Recursos de apoyo", "Herramientas, orientación e información.", "Recursos de apoyo", "sage"),
        ("✨", "Experimenta", "Actividades creativas y reflexivas.", "Actividades", "yellow"),
        ("🎨", "Exprésate", "Un espacio para escribir, crear y explorar.", "Espacio de expresión", "pink"),
        ("🌷", "Conoce el proyecto", "Descubre la identidad y propósito de VozLibre.", "Sobre VozLibre", "blue"),
    ]

    for start in range(0, 6, 3):
        cols = st.columns(3, gap="medium")

        for col, item in zip(cols, entries[start:start+3]):
            icon, title, desc, target, color = item

            with col:
                st.markdown(
                    f'<div class="vl-card {color}">'
                    f'<div style="font-size:2.3rem">{icon}</div>'
                    f'<h3>{title}</h3><p>{desc}</p></div>',
                    unsafe_allow_html=True
                )

                if st.button("Explorar →", key=f"home_{target}", use_container_width=True):
                    st.session_state.page = target
                    st.rerun()

    st.write("")

    left, right = st.columns([1.1, 1], gap="large")

    with left:
        st.image(IMAGES["flowers"], use_container_width=True)

        st.markdown("""
        <div class="vl-card peach">
        <h3>La curiosidad también es cuidado</h3>
        <p>Aprender sobre nosotros mismos y sobre los demás puede abrir
        nuevas perspectivas y preguntas.</p>
        </div>
        """, unsafe_allow_html=True)

    with right:
        st.markdown("""
        <div class="vl-paper">
        <div class="vl-kicker">Una pregunta para explorar</div>
        <div class="vl-quote">
        ¿Qué tema, idea o experiencia me gustaría comprender mejor?
        </div>
        <p>No tienes que responder aquí. Puedes llevar la pregunta contigo
        o escribirla en tu espacio personal.</p>
        </div>
        """, unsafe_allow_html=True)

        st.image(IMAGES["sky"], use_container_width=True)

    st.markdown("## Nuestra brújula")

    cols = st.columns(3)

    values = [
        ("Curiosidad", "Preguntar también es una forma de aprender.", "lav", "🔎"),
        ("Amabilidad", "Explorar sin exigirte respuestas perfectas.", "sage", "🌷"),
        ("Conexión", "Reconocer los apoyos y vínculos que te rodean.", "blue", "🫶"),
    ]

    for col, (title, desc, color, icon) in zip(cols, values):
        with col:
            st.markdown(
                f'<div class="vl-card {color}">'
                f'<div style="font-size:2rem">{icon}</div>'
                f'<h3>{title}</h3><p>{desc}</p></div>',
                unsafe_allow_html=True
            )

# ==========================================================
# 2. EXPLORA LA PSICOLOGÍA
# ==========================================================

elif page == "Explora la psicología":

    st.markdown('<div class="vl-kicker">Conceptos · Curiosidad · Aprendizaje</div>', unsafe_allow_html=True)
    st.title("Explora la psicología 🧠")

    st.write("Descubre temas psicológicos y explora sus conceptos, explicaciones y fuentes académicas.")

    search_topic = st.text_input(
        "Buscar tema",
        placeholder="Escribe emociones, memoria, relaciones..."
    )

    filtered_topics = [
        t for t in TOPICS
        if search_topic.lower() in (t["name"] + t["description"] + t["content"]).lower()
    ]

    if not filtered_topics:
        st.info("No encontramos coincidencias. Prueba con otra palabra.")

    for start in range(0, len(filtered_topics), 2):

        cols = st.columns(2, gap="medium")

        for col, topic in zip(cols, filtered_topics[start:start+2]):

            with col:

                st.markdown(
                    f'<div class="vl-card {topic["color"]}">'
                    f'<div style="font-size:2rem">{topic["icon"]}</div>'
                    f'<h3>{escape(topic["name"])}</h3>'
                    f'<p>{escape(topic["description"])}</p></div>',
                    unsafe_allow_html=True
                )

                with st.expander("Explorar tema y fuentes"):

                    st.write(topic["content"])

                    st.markdown("**Para seguir explorando:**")
                    st.write("¿Qué te gustaría investigar, aprender o comprender mejor?")

                    if "sources" in topic and topic["sources"]:
                        st.markdown("**Fuentes de referencia:**")
                        for title, url in topic["sources"]:
                            st.markdown(f"- [{title}]({url})")

                    st.caption("Contenido introductorio. Consulta fuentes académicas e institucionales para ampliar.")
                    # ==========================================================
# 3. ARTÍCULOS
# ==========================================================

elif page == "Artículos":

    st.markdown('<div class="vl-kicker">Lecturas · Ideas · Perspectivas</div>', unsafe_allow_html=True)
    st.title("Artículos 📖")

    st.write("Lecturas introductorias para explorar temas psicológicos y cotidianos con respaldo académico.")

    categories = ["Todos"] + sorted(set(a["category"] for a in ARTICLES))

    category = st.selectbox("Filtrar por tema", categories)

    filtered_articles = [
        a for a in ARTICLES
        if category == "Todos" or a["category"] == category
    ]

    if filtered_articles:

        featured = filtered_articles[0]

        st.image(featured["image"], use_container_width=True)

        st.markdown(
            f'<div class="vl-card lav">'
            f'<div class="vl-kicker">{escape(featured["category"])}</div>'
            f'<h2>{escape(featured["title"])}</h2>'
            f'<p>{escape(featured["intro"])}</p></div>',
            unsafe_allow_html=True
        )

        with st.expander("Leer artículo completo"):

            for paragraph in featured["paragraphs"]:
                st.write(paragraph)

            if "sources" in featured and featured["sources"]:
                st.markdown("---")
                st.markdown("**Fuentes y lecturas relacionadas:**")
                for title, url in featured["sources"]:
                    st.markdown(f"- [{title}]({url})")

            st.caption("Texto introductorio de VozLibre. Añade referencias verificadas antes de publicar.")

        remaining = filtered_articles[1:]

        for start in range(0, len(remaining), 2):

            cols = st.columns(2)

            for col, article in zip(cols, remaining[start:start+2]):

                with col:

                    st.image(article["image"], use_container_width=True)

                    st.markdown(
                        f'<div class="vl-card peach">'
                        f'<div class="vl-kicker">{escape(article["category"])}</div>'
                        f'<h3>{escape(article["title"])}</h3>'
                        f'<p>{escape(article["intro"])}</p></div>',
                        unsafe_allow_html=True
                    )

                    with st.expander("Leer"):

                        for paragraph in article["paragraphs"]:
                            st.write(paragraph)

                        if "sources" in article and article["sources"]:
                            st.markdown("---")
                            st.markdown("**Fuentes y lecturas relacionadas:**")
                            for title, url in article["sources"]:
                                st.markdown(f"- [{title}]({url})")

                        st.caption("Texto introductorio de VozLibre. Añade referencias verificadas antes de publicar.")

    st.markdown("""
    <div class="vl-band">
    📚 La información psicológica se explora mejor con curiosidad,
    contexto y fuentes confiables.
    </div>
    """, unsafe_allow_html=True)

# ==========================================================
# 4. RECURSOS DE APOYO
# ==========================================================

elif page == "Recursos de apoyo":

    st.markdown('<div class="vl-kicker">Orientación · Herramientas · Fuentes</div>', unsafe_allow_html=True)
    st.title("Recursos de apoyo 🌿")

    st.write("Ideas y recursos educativos que puedes explorar a tu ritmo. No todas las herramientas funcionan igual para todas las personas.")

    for start in range(0, len(RESOURCES), 3):

        cols = st.columns(3)

        for col, (title, desc, icon, color) in zip(cols, RESOURCES[start:start+3]):

            with col:

                st.markdown(
                    f'<div class="vl-card {color}">'
                    f'<div style="font-size:2rem">{icon}</div>'
                    f'<h3>{escape(title)}</h3>'
                    f'<p>{escape(desc)}</p></div>',
                    unsafe_allow_html=True
                )

    st.markdown("## Información confiable")

    st.markdown("""
    <div class="vl-card blue">
    <h3>🌐 Organizaciones e información</h3>
    <p>Consulta instituciones y fuentes de información que ofrecen
    contenidos de salud, bienestar y educación.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    - [Organización Mundial de la Salud](https://www.who.int/)
    - [UNICEF](https://www.unicef.org/)
    - [MedlinePlus](https://medlineplus.gov/)
    """)

    st.markdown("""
    <div class="vl-paper">
    <b>Buscar apoyo también es una opción.</b>
    <p>Si una situación te preocupa o resulta difícil manejarla,
    considera hablar con una persona de confianza o un profesional
    de salud. En caso de emergencia, contacta los servicios de
    emergencia de tu localidad.</p>
    </div>
    """, unsafe_allow_html=True)

# ==========================================================
# 5. ACTIVIDADES
# ==========================================================

elif page == "Actividades":

    st.markdown('<div class="vl-kicker">Creatividad · Exploración · Reflexión</div>', unsafe_allow_html=True)
    st.title("Actividades ✨")

    st.write("Elige una propuesta. Puedes hacerla mentalmente, en papel o utilizar este espacio.")

    for start in range(0, len(ACTIVITIES), 2):

        cols = st.columns(2)

        for col, (title, desc, icon, color) in zip(cols, ACTIVITIES[start:start+2]):

            with col:

                st.markdown(
                    f'<div class="vl-card {color}">'
                    f'<div style="font-size:2rem">{icon}</div>'
                    f'<h3>{escape(title)}</h3>'
                    f'<p>{escape(desc)}</p></div>',
                    unsafe_allow_html=True
                )

                with st.expander("Comenzar actividad"):

                    st.write(desc)

                    st.text_area(
                        "Espacio opcional",
                        placeholder="Puedes escribir, pensar o crear en otro lugar...",
                        key=f"activity_{title}"
                    )

                    st.caption("Este espacio es interactivo, pero no guarda tus respuestas de forma permanente.")

# ==========================================================
# 6. ESPACIO DE EXPRESIÓN
# ==========================================================

elif page == "Espacio de expresión":

    st.markdown('<div class="vl-kicker">Palabras · Arte · Ideas</div>', unsafe_allow_html=True)
    st.title("Espacio de expresión 🎨")

    st.image(IMAGES["art"], use_container_width=True)

    st.markdown("""
    <div class="vl-band">
    No necesitas encontrar las palabras perfectas.
    Puedes empezar por una idea.
    </div>
    """, unsafe_allow_html=True)

    kind = st.selectbox(
        "¿Qué quieres crear?",
        [
            "Reflexión",
            "Poema",
            "Carta que no enviaré",
            "Idea",
            "Diario breve",
            "Escritura libre"
        ]
    )

    prompts = {
        "Reflexión": "¿Qué idea te gustaría explorar con calma?",
        "Poema": "Una palabra, una imagen o un color pueden ser tu punto de partida.",
        "Carta que no enviaré": "Puedes escribir para ordenar ideas, sin necesidad de enviar ni compartir el texto.",
        "Idea": "Describe una idea que te gustaría desarrollar.",
        "Diario breve": "Puedes registrar una experiencia de manera general, sin incluir datos privados.",
        "Escritura libre": "Escribe libremente o utiliza este espacio para organizar tus ideas."
    }

    st.markdown(
        f'<div class="vl-card pink"><h3>{escape(prompts[kind])}</h3></div>',
        unsafe_allow_html=True
    )

    expression = st.text_area(
        "Tu espacio",
        height=280,
        placeholder="Escribe, crea, explora...",
        label_visibility="collapsed"
    )

    st.caption("Este espacio no publica tus textos. No introduzcas información sensible. El texto no se guarda de forma permanente.")

    st.markdown("### Un pequeño recordatorio")

    st.write("Expresarte no significa tener que compartirlo todo. Puedes conservar tus ideas para ti.")

# ==========================================================
# 7. SOBRE VOZLIBRE
# ==========================================================

elif page == "Sobre VozLibre":

    st.markdown('<div class="vl-kicker">Nuestra intención · Nuestra identidad</div>', unsafe_allow_html=True)
    st.title("Sobre VozLibre 🌷")

    left, right = st.columns([1, 1], gap="large")

    with left:

        st.image(IMAGES["flowers"], use_container_width=True)

    with right:

        st.markdown("""
        <div class="vl-card lav">
        <h3>¿Qué es VozLibre?</h3>
        <p>VozLibre es un proyecto digital educativo que busca acercar
        la psicología de manera accesible, creativa y respetuosa,
        mediante temas de exploración, artículos, recursos y actividades.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="vl-card sage">
        <h3>¿Por qué VozLibre?</h3>
        <p>El nombre representa la posibilidad de aprender, explorar
        ideas y expresarse. Un espacio que invita a la curiosidad,
        sin imponer respuestas ni juicios.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("## Nuestro propósito")

    cols = st.columns(3)

    values = [
        ("Aprender", "Acercar información psicológica clara y educativa.", "blue", "🧠"),
        ("Explorar", "Promover curiosidad, reflexión y autoconocimiento.", "sage", "🌱"),
        ("Expresar", "Fomentar creatividad e ideas en un espacio respetuoso.", "pink", "🎨")
    ]

    for col, (title, desc, color, icon) in zip(cols, values):

        with col:

            st.markdown(
                f'<div class="vl-card {color}">'
                f'<div style="font-size:2rem">{icon}</div>'
                f'<h3>{title}</h3><p>{desc}</p></div>',
                unsafe_allow_html=True
            )

    st.markdown("## Autoras")

    st.write("VozLibre es un proyecto creado y desarrollado colaborativamente por:")

    cols = st.columns(3, gap="medium")

    authors = [
        ("Vanessa", "lav", "🌷"),
        ("Dea", "pink", "🪻"),
        ("Fernanda", "sage", "🌿")
    ]

    for col, (name, color, icon) in zip(cols, authors):

        with col:

            st.markdown(
                f'<div class="vl-author {color}">'
                f'<div style="font-size:2.7rem">{icon}</div>'
                f'<h2>{name}</h2>'
                f'<p>Autora de VozLibre</p></div>',
                unsafe_allow_html=True
            )

    st.write("")

    st.markdown("""
    <div class="vl-band">
    Un espacio para aprender sin juzgar, explorar sin prisa
    y expresarse con libertad. 🌷
    </div>
    """, unsafe_allow_html=True)

    st.caption("VozLibre es un proyecto educativo. No sustituye el diagnóstico, tratamiento ni atención de profesionales de la salud mental.")

# ==========================================================
# BUSCADOR GLOBAL
# ==========================================================

st.markdown('<div class="vl-divider"></div>', unsafe_allow_html=True)

with st.expander("🔎 Buscar dentro de VozLibre"):

    search = st.text_input(
        "Busca temas, artículos, recursos o actividades",
        placeholder="Ej. emociones, comunicación, creatividad..."
    )

    if search:

        corpus = []

        for topic in TOPICS:

            corpus.append({
                "title": topic["name"],
                "desc": topic["description"],
                "page": "Explora la psicología",
                "words": topic["name"] + topic["description"] + topic["content"]
            })

        for article in ARTICLES:

            corpus.append({
                "title": article["title"],
                "desc": article["intro"],
                "page": "Artículos",
                "words": article["title"] + article["intro"] + article["category"] + " ".join(article["paragraphs"])
            })

        results = [item for item in corpus if search.lower() in item["words"].lower()]

        if results:
            for r in results:
                st.markdown(f"**{r['title']}** *(Sección: {r['page']})* — {r['desc']}")
        else:
            st.info("No se encontraron coincidencias para tu búsqueda.")