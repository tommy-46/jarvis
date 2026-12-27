import hmac
from datetime import date

import streamlit as st
from groq import Groq

st.set_page_config(page_title="J.A.R.V.I.S.", page_icon="🤖")
st.title("🤖 J.A.R.V.I.S.")

# Protezione con password: solo tu puoi usare il tuo Jarvis
if not st.session_state.get("ok"):
    pwd = st.text_input("Password", type="password")
    if pwd:
        if hmac.compare_digest(pwd.encode(), st.secrets["APP_PASSWORD"].encode()):
            st.session_state.ok = True
            st.rerun()
        st.error("Password errata")
    st.stop()

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

ISTRUZIONI = (
    "Sei Jarvis, l'assistente personale dell'utente. Rispondi in italiano, "
    "in modo cortese, conciso e con un pizzico di ironia britannica. "
    "Se non sai qualcosa, dillo. Non hai ancora accesso a Internet. "
    f"Oggi è {date.today():%d/%m/%Y}."
)

if "messaggi" not in st.session_state:
    st.session_state.messaggi = []

for m in st.session_state.messaggi:
    st.chat_message(m["role"]).markdown(m["content"])

domanda = st.chat_input("Come posso aiutarla?")
if domanda:
    st.chat_message("user").markdown(domanda)
    st.session_state.messaggi.append({"role": "user", "content": domanda})
    # Invia solo gli ultimi messaggi, per non superare i limiti gratuiti
    recenti = st.session_state.messaggi[-8:]
    try:
        with st.spinner("Sto elaborando..."):
            r = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[{"role": "system", "content": ISTRUZIONI}] + recenti,
                max_completion_tokens=2000,
            )
        risposta = r.choices[0].message.content
        st.chat_message("assistant").markdown(risposta)
        st.session_state.messaggi.append({"role": "assistant", "content": risposta})
    except Exception as e:
        st.error(f"Errore: {e}")
