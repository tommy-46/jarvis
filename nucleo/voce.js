// VOCE: microfono, invio dell'audio e lettura della risposta
let registratore = null, inAvvio = false, idVoce = null;

const mic = document.createElement("button");
mic.id = "mic";
mic.textContent = "Parla";
mic.style.cssText = "font:600 14px 'Chakra Petch',sans-serif;text-transform:uppercase;letter-spacing:.15em;padding:12px;color:#ffc247;background:#04101d;border:1px solid #ffc247;border-radius:4px 14px;cursor:pointer";
$("dock").appendChild(mic);

// Riascolto di prova della registrazione
const prova = document.createElement("audio");
prova.controls = true;
prova.style.cssText = "width:100%;display:none;flex:none";
$("dock").appendChild(prova);

mic.onclick = async () => {
  if(registratore){ registratore.stop(); return; }
  if(speechSynthesis.speaking){ speechSynthesis.cancel(); return; }
  if(inAvvio) return;
  inAvvio = true;
  // Sblocca la lettura vocale sui telefoni
  speechSynthesis.speak(new SpeechSynthesisUtterance(""));
  try {
    const flusso = await navigator.mediaDevices.getUserMedia({audio:true});
    const pezzi = [];
    const reg = new MediaRecorder(flusso);
    const limite = setTimeout(() => reg.stop(), 60000);
    reg.ondataavailable = e => pezzi.push(e.data);
    reg.onstop = () => {
      clearTimeout(limite);
      flusso.getTracks().forEach(x => x.stop());
      registratore = null;
      mic.textContent = "Parla";
      const audio = new Blob(pezzi, {type: reg.mimeType});
      prova.src = URL.createObjectURL(audio);
      prova.style.display = "block";
      invia(audio);
    };
    reg.start();
    registratore = reg;
    mic.textContent = "Ferma e invia";
    $("modo").textContent = "Microfono: " + flusso.getAudioTracks()[0].label;
  } catch(e) {
    $("modo").textContent = "Microfono non disponibile: controlla il permesso";
  }
  inAvvio = false;
};

function invia(audio){
  const lettore = new FileReader();
  lettore.onload = () => {
    const n = neuroni[scelto], id = Date.now();
    idVoce = attesa = id;
    $("risposta").style.display = "block";
    $("risposta").textContent = "Sto ascoltando la registrazione...";
    manda("streamlit:setComponentValue", {dataType:"json", value:{
      id, azione:"voce",
      testo: n && n[3] ? n[2] : "",
      audio: lettore.result.split(",")[1],
      nome: audio.type.includes("mp4") ? "voce.mp4" : "voce.webm"
    }});
    deseleziona();
  };
  lettore.readAsDataURL(audio);
}

function leggi(testo){
  const pulito = testo
    .replace(/\[\d+\]\s*https?:\/\/\S+/g, "")
    .replace(/https?:\/\/\S+/g, "")
    .replace(/[\[【][^\]】]*[\]】]/g, "")
    .replace(/[*#]/g, "");
  const voci = speechSynthesis.getVoices().filter(v => v.lang.startsWith("it"));
  const voce = voci.find(v => /Diego/i.test(v.name)) || voci.find(v => /Giuseppe/i.test(v.name)) || voci[0];
  $("modo").textContent = "Voce: " + (voce ? voce.name : "predefinita");
  speechSynthesis.cancel();
  // Una frase alla volta: i testi lunghi altrimenti si interrompono
  pulito.split(/(?<=[.!?])\s+|\n+/).filter(f => f.trim()).forEach(frase => {
    const u = new SpeechSynthesisUtterance(frase);
    u.lang = "it-IT";
    if(voce) u.voice = voce;
    speechSynthesis.speak(u);
  });
}

addEventListener("message", e => {
  if(e.data.type !== "streamlit:render") return;
  const a = e.data.args;
  if(idVoce && a.fatto === idVoce && a.ultima){ idVoce = null; leggi(a.ultima.r); }
});
speechSynthesis.getVoices();
