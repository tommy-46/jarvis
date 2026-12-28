import os

import streamlit as st
import streamlit.components.v1 as components

nucleo = components.declare_component(
    "nucleo", path=os.path.join(os.path.dirname(os.path.abspath(__file__)), "nucleo")
)

STILE = """<style>
[data-testid="stAppViewContainer"] {
  background: radial-gradient(circle at 50% 20%, #10304d 0%, #050d18 65%);
}
[data-testid="stHeader"], [data-testid="stBottom"] > div { background: transparent; }
[data-testid="stSidebar"] { border-right: 1px solid #9a6a1c; }
[data-testid="stChatMessage"] {
  background: rgba(16, 45, 70, .55);
  border: 1px solid #9a6a1c;
  border-radius: 4px 16px;
}
[data-testid="stChatInput"] > div { border: 1px solid #ffc247; }
</style>"""


def applica_grafica():
    st.markdown(STILE, unsafe_allow_html=True)
    if not st.session_state.get("ok"):
        return None
    scelta = nucleo(key="nucleo", default=None)
    # Esegue ogni clic una volta sola
    if scelta and scelta["id"] != st.session_state.get("ultimo_clic"):
        st.session_state.ultimo_clic = scelta["id"]
        return scelta["testo"]
    return None
