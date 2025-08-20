import streamlit as st
import requests
import time
import os
from io import BytesIO

# ==============================
# CONFIG
# ==============================
st.set_page_config(page_title="Localize Video", page_icon="🌍", layout="wide")

API_KEY = "1fcf0306-8def-4e89-8917-b5881df67e64"  # ← Put your Camb.AI key here
HEADERS = {"x-api-key": API_KEY}

# Camb.AI endpoints
TRANSCRIBE_URL = "https://client.camb.ai/apis/transcribe"
TRANSCRIBE_STATUS_URL = "https://client.camb.ai/apis/transcribe/{task_id}"
TRANSCRIBE_RESULT_URL = "https://client.camb.ai/apis/transcription-result/{run_id}"

TRANSLATE_URL = "https://client.camb.ai/apis/translate"
TRANSLATE_STATUS_URL = "https://client.camb.ai/apis/translate/{task_id}"
TRANSLATE_RESULT_URL = "https://client.camb.ai/apis/translation-result/{run_id}"

TTS_URL = "https://client.camb.ai/apis/tts"
TTS_STATUS_URL = "https://client.camb.ai/apis/tts/{task_id}"
TTS_RESULT_URL = "https://client.camb.ai/apis/tts-result/{run_id}"

# Languages
LANGUAGES = {
    "English": 1,
    "German": 31,
    "Spanish": 54,
    "Hindi": 81,
}

DEFAULT_VOICE_ID = 131875  # change if you have preferred voice


# ==============================
# STYLE (CSS)
# ==============================
st.markdown(
    """
<style>
/* page bg + fonts */
html, body, [class*="css"]  {
  font-family: 'Inter', system-ui, -apple-system, Segoe UI, Roboto, Helvetica, Arial, 'Apple Color Emoji','Segoe UI Emoji';
}
.block-container {padding-top: 1.5rem; max-width: 1350px;}
/* header */
.app-title {
  font-size: 2.1rem;
  font-weight: 800;
  letter-spacing: -0.02em;
  margin-bottom: .2rem;
}
.app-subtitle {
  opacity: .8;
  margin-top: -.2rem;
}
/* glass cards */
.card {
  background: rgba(255,255,255,0.65);
  border: 1px solid rgba(200,200,200,.35);
  border-radius: 18px;
  padding: 1rem 1.25rem;
  box-shadow: 0 12px 30px rgba(0,0,0,.06);
  backdrop-filter: blur(6px);
}
.card.dense { padding: .75rem 1rem; }
/* chips */
.chip {
  display: inline-flex; align-items:center; gap:.45rem;
  border-radius: 999px; padding: .22rem .7rem; font-size:.82rem;
  background: linear-gradient(135deg, #eef6ff, #f8fbff);
  border: 1px solid #e3efff; color:#245fda; font-weight:600;
}
.chip.success { background: #ecfdf5; border-color:#bbf7d0; color:#047857; }
.chip.warn { background: #fff7ed; border-color:#fed7aa; color:#c2410c; }
.chip.fail { background: #fef2f2; border-color:#fecaca; color:#b91c1c; }
/* section titles */
.h6 {
  font-weight: 700; font-size: 0.95rem; opacity:.9; margin-bottom:.35rem;
}
.big-btn {
  display:inline-flex; align-items:center; gap:.5rem;
  font-weight:700; padding:.7rem 1rem; border-radius:12px; border:1px solid #e9e9e9;
  background: linear-gradient(180deg, #fff, #f7f7f7);
  box-shadow: 0 10px 22px rgba(0,0,0,.05);
}
hr.soft { border: none; height: 1px; background: linear-gradient(90deg,transparent,#eaeaea,transparent); margin: 1rem 0; }
.sidebar-note {font-size:.85rem; opacity:.85;}
.stTabs [data-baseweb="tab-list"] { gap: 6px; }
.stTabs [data-baseweb="tab"] {
  height: 40px; white-space: pre-wrap; background: #fafafa; border-radius: 10px;
  border: 1px solid #ededed; padding: 0 12px;
}
.stTabs [aria-selected="true"] {
  background: #eef6ff; border-color: #cfe4ff; color: #245fda;
}
</style>
    """,
    unsafe_allow_html=True,
)

# ==============================
# SESSION STATE
# ==============================
if "transcript_text" not in st.session_state:
    st.session_state.transcript_text = None
if "transcribe_run_id" not in st.session_state:
    st.session_state.transcribe_run_id = None
if "translations" not in st.session_state:
    # { "German": {"text": "...", "tts_file": b"..."} }
    st.session_state.translations = {}
if "task_ids" not in st.session_state:
    st.session_state.task_ids = {}  # store last task ids if you want


# ==============================
# HELPERS
# ==============================
def create_transcription(file_path, lang_code: int) -> str:
    with open(file_path, "rb") as f:
        files = {"file": f, "media_file": f}
        data = {"language": str(lang_code)}
        resp = requests.post(TRANSCRIBE_URL, headers=HEADERS, files=files, data=data)
    resp.raise_for_status()
    return resp.json().get("task_id")


def wait_for_status(status_url_tmpl: str, task_id: str, poll_secs: int = 3, label: str = "Processing"):
    status_area = st.empty()
    prog = st.progress(0, text=f"{label}…")
    ticks = 0
    while True:
        r = requests.get(status_url_tmpl.format(task_id=task_id), headers=HEADERS)
        r.raise_for_status()
        data = r.json()
        status = (data.get("status") or data.get("Status") or "").upper()
        run_id = data.get("run_id")
        chip = f'<span class="chip warn">⏳ {status}</span>'
        if status == "SUCCESS":
            chip = f'<span class="chip success">✅ SUCCESS</span>'
        if status == "FAILED" or status == "ERROR":
            chip = f'<span class="chip fail">❌ {status}</span>'
        status_area.markdown(f'<div class="card dense"><div class="h6">{label}</div>{chip}</div>', unsafe_allow_html=True)

        ticks = (ticks + 1) % 100
        prog.progress(ticks, text=f"{label}…")
        if status == "SUCCESS":
            prog.progress(100, text=f"{label} done")
            return run_id
        if status in ("FAILED", "ERROR"):
            prog.empty()
            return None
        time.sleep(poll_secs)


def fetch_transcript(run_id: int) -> str:
    r = requests.get(TRANSCRIBE_RESULT_URL.format(run_id=run_id), headers=HEADERS)
    r.raise_for_status()
    data = r.json()
    # Camb returns: { "transcript": [ {start, end, text, speaker}, ... ] }
    parts = [seg.get("text", "") for seg in data.get("transcript", [])]
    return "\n".join([p for p in parts if p.strip()])


def translate_text(text: str, source_lang: int, target_lang: int) -> str:
    payload = {"source_language": source_lang, "target_language": target_lang, "texts": [text]}
    r = requests.post(TRANSLATE_URL, json=payload, headers=HEADERS)
    r.raise_for_status()
    task_id = r.json().get("task_id")
    run_id = wait_for_status(TRANSLATE_STATUS_URL, task_id, poll_secs=3, label="Translating")
    if not run_id:
        raise RuntimeError("Translation failed")
    rr = requests.get(TRANSLATE_RESULT_URL.format(run_id=run_id), headers=HEADERS)
    rr.raise_for_status()
    return "\n".join(rr.json().get("texts", []))


def tts_generate_and_download(text: str, lang_code: int, voice_id: int = DEFAULT_VOICE_ID) -> bytes:
    payload = {"text": text, "voice_id": voice_id, "language": lang_code}
    r = requests.post(TTS_URL, json=payload, headers=HEADERS)
    r.raise_for_status()
    task_id = r.json().get("task_id")
    run_id = wait_for_status(TTS_STATUS_URL, task_id, poll_secs=3, label="Generating speech")
    if not run_id:
        raise RuntimeError("TTS failed")

    # Stream and collect to bytes
    res = requests.get(TTS_RESULT_URL.format(run_id=run_id), headers=HEADERS, stream=True)
    res.raise_for_status()
    buf = BytesIO()
    for chunk in res.iter_content(chunk_size=1024):
        if chunk:
            buf.write(chunk)
    return buf.getvalue()  # raw audio bytes (e.g., FLAC)


# ==============================
# SIDEBAR
# ==============================
with st.sidebar:
    st.markdown("### ⚙️ Controls")
    st.markdown('<span class="sidebar-note">Choose languages & run pipeline</span>', unsafe_allow_html=True)
    source_lang = st.selectbox("Original language", list(LANGUAGES.keys()), index=0)
    targets = st.multiselect("Translate into", [l for l in LANGUAGES.keys() if l != source_lang], default=["German", "Hindi", "Spanish"])
    st.markdown("—")
    st.caption("💡 Tip: You can run translation + TTS multiple times without re-transcribing, as long as the page stays open.")

# ==============================
# HEADER
# ==============================
st.markdown('<div class="app-title">🌍 Localize Video</div>', unsafe_allow_html=True)
st.markdown('<div class="app-subtitle">Transcribe → Translate → Generate Speech — all in one place.</div>', unsafe_allow_html=True)
st.markdown('<hr class="soft">', unsafe_allow_html=True)

# ==============================
# MAIN LAYOUT
# ==============================
left, right = st.columns([1.1, 1])

with left:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="h6">🎥 Upload Video</div>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader("MP4 only", type=["mp4"], label_visibility="collapsed")
    if uploaded_file:
        st.video(uploaded_file)
    st.markdown('</div>', unsafe_allow_html=True)

with right:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="h6">🚀 Actions</div>', unsafe_allow_html=True)

    colA, colB = st.columns([1, 1])
    with colA:
        run_btn = st.button("Transcribe", type="primary", use_container_width=True)
    with colB:
        translate_btn = st.button("Translate + TTS", use_container_width=True)

    # small hints
    if st.session_state.transcript_text:
        st.markdown('<span class="chip success">Transcript ready</span>', unsafe_allow_html=True)
    else:
        st.markdown('<span class="chip">No transcript yet</span>', unsafe_allow_html=True)

    if st.session_state.translations:
        st.write("")
        st.markdown('<span class="chip success">Translations available</span>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<hr class="soft">', unsafe_allow_html=True)

# Tabs area
tabs = st.tabs(["📝 Transcript", "🌐 Translations", "🔊 Audio"])

# ==============================
# ACTION: TRANSCRIBE
# ==============================
if run_btn:
    if not uploaded_file:
        st.error("Please upload a video file first.")
    else:
        temp_file_path = "temp_uploaded.mp4"
        with open(temp_file_path, "wb") as f:
            f.write(uploaded_file.read())

        try:
            st.info("Creating transcription task…")
            task_id = create_transcription(temp_file_path, LANGUAGES[source_lang])
            st.session_state.task_ids["transcribe"] = task_id

            run_id = wait_for_status(TRANSCRIBE_STATUS_URL, task_id, poll_secs=3, label="Transcribing")
            if not run_id:
                st.error("Transcription failed.")
            else:
                st.session_state.transcribe_run_id = run_id
                text = fetch_transcript(run_id)
                if text.strip():
                    st.session_state.transcript_text = text
                    st.success("Transcription complete.")
                else:
                    st.warning("No transcription text returned.")
        except requests.exceptions.RequestException as e:
            st.error(f"Transcription error: {e}")
        finally:
            if os.path.exists(temp_file_path):
                os.remove(temp_file_path)

# ==============================
# ACTION: TRANSLATE + TTS
# ==============================
if translate_btn:
    if not st.session_state.transcript_text:
        st.error("Transcribe first — no transcript found.")
    elif not targets:
        st.warning("Select at least one target language in the sidebar.")
    else:
        for lang in targets:
            block = st.container()
            with block:
                st.markdown(f'<div class="card"><div class="h6">🌐 {lang}</div>', unsafe_allow_html=True)

                # translate
                try:
                    translated = translate_text(
                        st.session_state.transcript_text,
                        LANGUAGES[source_lang],
                        LANGUAGES[lang],
                    )
                    st.session_state.translations.setdefault(lang, {})["text"] = translated
                    st.markdown('<span class="chip success">✅ Translation done</span>', unsafe_allow_html=True)
                    st.text_area(f"{lang} Translation", translated, height=180)
                except Exception as e:
                    st.markdown('<span class="chip fail">❌ Translation failed</span>', unsafe_allow_html=True)
                    st.error(str(e))
                    st.markdown('</div>', unsafe_allow_html=True)
                    continue

                # tts
                try:
                    audio_bytes = tts_generate_and_download(
                        st.session_state.translations[lang]["text"],
                        LANGUAGES[lang],
                        voice_id=DEFAULT_VOICE_ID,
                    )
                    st.session_state.translations[lang]["tts_file"] = audio_bytes
                    st.markdown('<span class="chip success">✅ TTS ready</span>', unsafe_allow_html=True)
                    st.audio(audio_bytes, format="audio/flac")
                    st.download_button(
                        label=f"⬇️ Download {lang} Speech",
                        data=audio_bytes,
                        file_name=f"{lang}_speech.flac",
                        mime="audio/flac",
                        use_container_width=True,
                    )
                except Exception as e:
                    st.markdown('<span class="chip fail">❌ TTS failed</span>', unsafe_allow_html=True)
                    st.error(str(e))

                st.markdown('</div>', unsafe_allow_html=True)

# ==============================
# TABS CONTENT
# ==============================
with tabs[0]:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="h6">📝 Transcript</div>', unsafe_allow_html=True)
    if st.session_state.transcript_text:
        st.text_area("Original Transcript", st.session_state.transcript_text, height=300, label_visibility="collapsed")
    else:
        st.info("No transcript yet. Upload a video and click **Transcribe**.")
    st.markdown('</div>', unsafe_allow_html=True)

with tabs[1]:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="h6">🌐 Translations</div>', unsafe_allow_html=True)
    if not st.session_state.translations:
        st.info("No translations yet. Pick target languages and click **Translate + TTS**.")
    else:
        for lang, blob in st.session_state.translations.items():
            st.markdown(f"**{lang}**")
            st.text_area(f"{lang} Translation", blob.get("text",""), height=180, label_visibility="collapsed")
            st.markdown('<hr class="soft">', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with tabs[2]:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="h6">🔊 Generated Speech</div>', unsafe_allow_html=True)
    if not st.session_state.translations:
        st.info("No audio yet. Run **Translate + TTS** first.")
    else:
        for lang, blob in st.session_state.translations.items():
            audio_bytes = blob.get("tts_file")
            if audio_bytes:
                st.markdown(f"**{lang}**")
                st.audio(audio_bytes, format="audio/flac")
                st.download_button(
                    f"Download {lang} Speech",
                    data=audio_bytes,
                    file_name=f"{lang}_speech.flac",
                    mime="audio/flac",
                    use_container_width=True,
                )
                st.markdown('<hr class="soft">', unsafe_allow_html=True)
            else:
                st.markdown(f"**{lang}**")
                st.warning("No audio generated for this language yet.")
    st.markdown('</div>', unsafe_allow_html=True)
