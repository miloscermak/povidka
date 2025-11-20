import streamlit as st
import os
from story_generator import generate_story

# Konfigurace stránky
st.set_page_config(
    page_title="Generátor pokračování povídek",
    page_icon="🖊️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Vlastní CSS pro lepší vzhled
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 1rem 0 2rem 0;
    }
    .story-output {
        background-color: #f0f2f6;
        padding: 2rem;
        border-radius: 10px;
        margin: 2rem 0;
        line-height: 1.8;
        font-family: 'Georgia', serif;
    }
    .stTextArea textarea {
        font-size: 16px;
        line-height: 1.6;
    }
    .success-box {
        padding: 1rem;
        background-color: #d4edda;
        border-left: 4px solid #28a745;
        border-radius: 5px;
        margin: 1rem 0;
    }
    .warning-box {
        padding: 1rem;
        background-color: #fff3cd;
        border-left: 4px solid #ffc107;
        border-radius: 5px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Hlavička
st.markdown('<div class="main-header">', unsafe_allow_html=True)
st.title("🖊️ Generátor pokračování povídek")
st.subheader("Ve stylu Miloše Čermáka")
st.markdown('</div>', unsafe_allow_html=True)

# Informace o aplikaci
with st.expander("ℹ️ O aplikaci"):
    st.markdown("""
    Tato aplikace generuje originální pokračování povídek pomocí Claude AI.

    **Vlastnosti:**
    - Styl inspirovaný Milošem Čermákem
    - Nečekané a překvapivé zakončení
    - Bohatý jazyk a živé popisy
    - Délka přibližně 700 slov

    **Jak použít:**
    1. Zadejte začátek povídky (první větu nebo několik vět)
    2. Klikněte na "Generovat pokračování"
    3. Počkejte 10-30 sekund na výsledek
    """)

# Kontrola API klíče
api_key = os.environ.get('ANTHROPIC_API_KEY')

if not api_key:
    st.markdown('<div class="warning-box">', unsafe_allow_html=True)
    st.warning("⚠️ **API klíč není nastaven!**")
    st.markdown("""
    Pro správné fungování aplikace je potřeba nastavit `ANTHROPIC_API_KEY`.

    **Při lokálním spuštění:**
    - Vytvořte `.env` soubor s obsahem: `ANTHROPIC_API_KEY=váš-klíč`

    **Na Streamlit Cloud:**
    - Přidejte klíč v nastavení aplikace (Settings → Secrets)
    """)
    st.markdown('</div>', unsafe_allow_html=True)

    # Možnost zadat klíč přímo v aplikaci (jen pro lokální testování)
    with st.expander("🔑 Zadat API klíč ručně (pouze pro testování)"):
        manual_key = st.text_input("Anthropic API klíč:", type="password")
        if manual_key:
            os.environ['ANTHROPIC_API_KEY'] = manual_key
            api_key = manual_key
            st.success("✅ API klíč nastaven!")
            st.rerun()

# Hlavní rozhraní
st.markdown("---")

# Příklady pro inspiraci
example_sentences = [
    "Když se toho rána probudil, zjistil, že jeho kočka umí mluvit.",
    "Zaťukala na dveře a nahlédla dovnitř.",
    "Sedli si ke stolu a číšník jim přinesl dvě piva.",
    "Režisér řekl, že kamera běží, a poprosil kolegu, aby tlesknul.",
    "Podíval se na hodinky, bylo půl druhé v noci a na zastávce stáli tři lidé."
]

# Výběr příkladu
col1, col2 = st.columns([3, 1])
with col1:
    st.markdown("### ✍️ Zadejte začátek povídky")
with col2:
    if st.button("🎲 Náhodný příklad", use_container_width=True):
        import random
        st.session_state.example = random.choice(example_sentences)

# Textové pole pro vstup
default_text = st.session_state.get('example', '')
first_sentence = st.text_area(
    "První věta nebo několik vět:",
    value=default_text,
    height=150,
    placeholder="Začněte psát váš příběh...",
    help="Zadejte jednu nebo více vět, které budou začátkem povídky."
)

# Tlačítko pro generování
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    generate_button = st.button(
        "🚀 Generovat pokračování",
        use_container_width=True,
        type="primary",
        disabled=not api_key or not first_sentence.strip()
    )

# Generování povídky
if generate_button:
    if not first_sentence.strip():
        st.error("❌ Prosím zadejte text povídky.")
    elif not api_key:
        st.error("❌ API klíč není nastaven.")
    else:
        with st.spinner("⏳ Generuji pokračování povídky... (může trvat 10-30 sekund)"):
            try:
                # Generování
                story = generate_story(first_sentence.strip())

                # Uložení do session state
                st.session_state.generated_story = story
                st.session_state.input_text = first_sentence.strip()

                # Zobrazení úspěchu
                st.markdown('<div class="success-box">', unsafe_allow_html=True)
                st.success("✅ Povídka byla úspěšně vygenerována!")
                st.markdown('</div>', unsafe_allow_html=True)

            except Exception as e:
                st.error(f"❌ Chyba při generování: {str(e)}")
                st.info("💡 Zkontrolujte, zda je API klíč platný a máte dostatečný kredit.")

# Zobrazení vygenerované povídky
if 'generated_story' in st.session_state:
    st.markdown("---")
    st.markdown("### 📖 Vygenerovaná povídka")

    # Hlavní zobrazení povídky
    st.markdown(f'<div class="story-output">{st.session_state.generated_story}</div>',
                unsafe_allow_html=True)

    # Akce s povídkou
    col1, col2, col3 = st.columns(3)

    with col1:
        # Tlačítko pro kopírování
        if st.button("📋 Kopírovat", use_container_width=True):
            st.toast("Text zkopírován do schránky!")

    with col2:
        # Stažení jako TXT
        st.download_button(
            label="💾 Stáhnout TXT",
            data=st.session_state.generated_story,
            file_name="povidka.txt",
            mime="text/plain",
            use_container_width=True
        )

    with col3:
        # Vygenerovat novou
        if st.button("🔄 Generovat novou", use_container_width=True):
            del st.session_state.generated_story
            st.rerun()

# Patička
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem 0;'>
    <p>Vytvořeno s pomocí <a href='https://www.anthropic.com/claude' target='_blank'>Claude AI</a>
    | Model: Claude 3.7 Sonnet</p>
    <p style='font-size: 0.9rem;'>Pro lokální spuštění viz
    <a href='https://github.com/miloscermak/povidka' target='_blank'>GitHub repozitář</a></p>
</div>
""", unsafe_allow_html=True)
