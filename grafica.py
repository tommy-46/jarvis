import streamlit as st

STILE = """<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@600&display=swap');
[data-testid="stAppViewContainer"] {
  background: radial-gradient(circle at 50% 0%, #0d2a45 0%, #050d18 60%);
}
[data-testid="stHeader"], [data-testid="stBottom"] > div { background: transparent; }
[data-testid="stSidebar"] { border-right: 1px solid #1c6f8c; }
[data-testid="stChatMessage"] {
  background: rgba(16, 45, 70, .55);
  border: 1px solid #1c6f8c;
  border-radius: 4px 16px 4px 16px;
}
[data-testid="stChatInput"] > div {
  border: 1px solid #39d5ff;
  box-shadow: 0 0 12px rgba(57, 213, 255, .35);
}
.testata { display: flex; flex-direction: column; align-items: center; gap: 14px; margin-bottom: 20px; }
.reattore {
  width: 96px; height: 96px; border-radius: 50%; position: relative;
  border: 3px solid #39d5ff;
  background: radial-gradient(circle, #fff 0 14%, #39d5ff 30%, #06243a 52%);
  animation: pulsa 3s ease-in-out infinite;
}
.reattore::after {
  content: ""; position: absolute; inset: 8px; border-radius: 50%;
  background: repeating-conic-gradient(#9aeaff 0 20deg, transparent 20deg 36deg);
  -webkit-mask: radial-gradient(circle, transparent 0 62%, #000 64%);
  mask: radial-gradient(circle, transparent 0 62%, #000 64%);
}
.nome {
  font-family: 'Orbitron', sans-serif; font-size: clamp(1.6rem, 8vw, 2.4rem);
  letter-spacing: .18em; color: #d9f7ff; text-shadow: 0 0 14px #39d5ff;
}
@keyframes pulsa {
  0%, 100% { box-shadow: 0 0 14px #39d5ff, inset 0 0 10px #39d5ff; }
  50% { box-shadow: 0 0 34px #39d5ff, inset 0 0 18px #39d5ff; }
}
@media (prefers-reduced-motion: reduce) { .reattore { animation: none; } }
</style>"""

TESTATA = '<div class="testata"><div class="reattore"></div><div class="nome">J.A.R.V.I.S.</div></div>'


def applica_grafica():
    st.markdown(STILE + "\n" + TESTATA, unsafe_allow_html=True)
