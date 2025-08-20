# import streamlit as st
# import requests
# import time
# import os

# # Camb.AI API endpoints
# TRANSCRIBE_URL = "https://client.camb.ai/apis/transcribe"
# STATUS_URL = "https://client.camb.ai/apis/transcribe/{task_id}"
# RESULT_URL = "https://client.camb.ai/apis/transcription-result/{run_id}"

# TRANSLATE_URL = "https://client.camb.ai/apis/translate"
# TRANSLATE_STATUS_URL = "https://client.camb.ai/apis/translate/{task_id}"
# TRANSLATE_RESULT_URL = "https://client.camb.ai/apis/translation-result/{run_id}"

# # Your Camb.AI API key
# API_KEY = "1fcf0306-8def-4e89-8917-b5881df67e64"  # 🔑 Replace with your API key
# headers = {"x-api-key": API_KEY}

# # Language mapping
# LANGUAGES = {
#     "English": 1,
#     "German": 31,
#     "Spanish": 54,
#     "Hindi": 81
# }

# # ---------- Helper Functions ----------
# def create_transcription(file_path, lang_code):
#     with open(file_path, "rb") as f:
#         files = {"file": f, "media_file": f}
#         payload = {"language": str(lang_code)}
#         response = requests.post(TRANSCRIBE_URL, data=payload, files=files, headers=headers)
#     response.raise_for_status()
#     return response.json().get("task_id")

# def check_status(task_id):
#     response = requests.get(STATUS_URL.format(task_id=task_id), headers=headers)
#     response.raise_for_status()
#     data = response.json()
#     return data.get("status"), data.get("run_id")

# def get_transcription_text(run_id):
#     response = requests.get(RESULT_URL.format(run_id=run_id), headers=headers)
#     response.raise_for_status()
#     data = response.json()
#     transcript_data = data.get("transcript", [])
#     return "\n".join([seg["text"] for seg in transcript_data if "text" in seg])

# def create_translation(text, source_lang, target_lang):
#     payload = {
#         "source_language": source_lang,
#         "target_language": target_lang,
#         "texts": [text]
#     }
#     response = requests.post(TRANSLATE_URL, json=payload, headers=headers)
#     response.raise_for_status()
#     return response.json().get("task_id")

# def check_translation_status(task_id):
#     response = requests.get(TRANSLATE_STATUS_URL.format(task_id=task_id), headers=headers)
#     response.raise_for_status()
#     data = response.json()
#     return data.get("status"), data.get("run_id")

# def get_translation_text(run_id):
#     response = requests.get(TRANSLATE_RESULT_URL.format(run_id=run_id), headers=headers)
#     response.raise_for_status()
#     data = response.json()
#     return "\n".join(data.get("texts", []))

# # ---------- Streamlit UI ----------
# st.set_page_config(page_title="Localize Video", page_icon="🌍", layout="wide")
# st.title("🌍 Localize Video")

# st.markdown("Upload your **video file**, select the original language, and get transcriptions + translations instantly!")

# uploaded_file = st.file_uploader("📂 Upload MP4 file", type=["mp4"])

# if uploaded_file:
#     st.video(uploaded_file)  # 🎥 Display uploaded video

# orig_lang = st.selectbox("🌍 Original Language of Video", list(LANGUAGES.keys()), index=0)
# target_langs = st.multiselect("🌐 Translate Transcript into", ["German", "Hindi", "Spanish"])

# if uploaded_file and st.button("🚀 Start Processing"):
#     temp_file_path = os.path.join("temp_uploaded.mp4")
#     with open(temp_file_path, "wb") as f:
#         f.write(uploaded_file.read())

#     st.info("⏳ Creating transcription task...")
#     try:
#         task_id = create_transcription(temp_file_path, LANGUAGES[orig_lang])

#         with st.spinner("Processing transcription..."):
#             while True:
#                 status, run_id = check_status(task_id)
#                 if status == "SUCCESS":
#                     st.success(f"✅ Transcription completed! Run ID: {run_id}")
#                     transcription_text = get_transcription_text(run_id)
#                     st.subheader("📄 Original Transcript")
#                     st.text_area("Transcript", transcription_text, height=250)
#                     break
#                 elif status == "FAILED":
#                     st.error("❌ Transcription failed.")
#                     transcription_text = None
#                     break
#                 time.sleep(5)

#         # Run translations
#         if transcription_text and target_langs:
#             st.subheader("🌐 Translations")
#             for lang in target_langs:
#                 st.info(f"🔄 Translating into {lang}...")
#                 task_id = create_translation(transcription_text, LANGUAGES[orig_lang], LANGUAGES[lang])

#                 while True:
#                     status, run_id = check_translation_status(task_id)
#                     if status == "SUCCESS":
#                         translated_text = get_translation_text(run_id)
#                         st.success(f"✅ Translation into {lang} completed!")
#                         st.text_area(f"📖 {lang} Translation", translated_text, height=200)
#                         break
#                     elif status == "FAILED":
#                         st.error(f"❌ Translation into {lang} failed.")
#                         break
#                     time.sleep(3)

#     except requests.exceptions.RequestException as e:
#         st.error(f"Error: {e}")
#     finally:
#         if os.path.exists(temp_file_path):
#             os.remove(temp_file_path)



import streamlit as st
import requests
import time
import os

# Camb.AI API endpoints
TRANSCRIBE_URL = "https://client.camb.ai/apis/transcribe"
STATUS_URL = "https://client.camb.ai/apis/transcribe/{task_id}"
RESULT_URL = "https://client.camb.ai/apis/transcription-result/{run_id}"

TRANSLATE_URL = "https://client.camb.ai/apis/translate"
TRANSLATE_STATUS_URL = "https://client.camb.ai/apis/translate/{task_id}"
TRANSLATE_RESULT_URL = "https://client.camb.ai/apis/translation-result/{run_id}"

TTS_URL = "https://client.camb.ai/apis/tts"
TTS_STATUS_URL = "https://client.camb.ai/apis/tts/{task_id}"
TTS_RESULT_URL = "https://client.camb.ai/apis/tts-result/{run_id}"

# Your Camb.AI API key
API_KEY = "1fcf0306-8def-4e89-8917-b5881df67e64"  # 🔑 Replace with your API key
headers = {"x-api-key": API_KEY}

# Language mapping
LANGUAGES = {
    "English": 1,
    "German": 31,
    "Spanish": 54,
    "Hindi": 81
}

# ---------- Helper Functions ----------
def create_transcription(file_path, lang_code):
    with open(file_path, "rb") as f:
        files = {"file": f, "media_file": f}
        payload = {"language": str(lang_code)}
        response = requests.post(TRANSCRIBE_URL, data=payload, files=files, headers=headers)
    response.raise_for_status()
    return response.json().get("task_id")

def check_status(task_id):
    response = requests.get(STATUS_URL.format(task_id=task_id), headers=headers)
    response.raise_for_status()
    data = response.json()
    return data.get("status"), data.get("run_id")

def get_transcription_text(run_id):
    response = requests.get(RESULT_URL.format(run_id=run_id), headers=headers)
    response.raise_for_status()
    data = response.json()
    transcript_data = data.get("transcript", [])
    return "\n".join([seg["text"] for seg in transcript_data if "text" in seg])

def create_translation(text, source_lang, target_lang):
    payload = {
        "source_language": source_lang,
        "target_language": target_lang,
        "texts": [text]
    }
    response = requests.post(TRANSLATE_URL, json=payload, headers=headers)
    response.raise_for_status()
    return response.json().get("task_id")

def check_translation_status(task_id):
    response = requests.get(TRANSLATE_STATUS_URL.format(task_id=task_id), headers=headers)
    response.raise_for_status()
    data = response.json()
    return data.get("status"), data.get("run_id")

def get_translation_text(run_id):
    response = requests.get(TRANSLATE_RESULT_URL.format(run_id=run_id), headers=headers)
    response.raise_for_status()
    data = response.json()
    return "\n".join(data.get("texts", []))

# ---------- TTS Helpers ----------
def create_tts(text, lang_code, voice_id=131875):
    payload = {"text": text, "voice_id": voice_id, "language": lang_code}
    response = requests.post(TTS_URL, json=payload, headers=headers)
    response.raise_for_status()
    return response.json().get("task_id")

def check_tts_status(task_id):
    response = requests.get(TTS_STATUS_URL.format(task_id=task_id), headers=headers)
    response.raise_for_status()
    data = response.json()
    return data.get("status"), data.get("run_id")

def download_audio(run_id, output_filename="output.flac"):
    response = requests.get(TTS_RESULT_URL.format(run_id=run_id), headers=headers, stream=True)
    response.raise_for_status()
    with open(output_filename, "wb") as audio_file:
        for chunk in response.iter_content(chunk_size=1024):
            if chunk:
                audio_file.write(chunk)
    return output_filename

# ---------- Streamlit UI ----------
st.set_page_config(page_title="Localize Video", page_icon="🌍", layout="wide")
st.title("🌍 Localize Video")

st.markdown("Upload your **video file**, select the original language, and get transcriptions + translations + TTS instantly!")

uploaded_file = st.file_uploader("📂 Upload MP4 file", type=["mp4"])

if uploaded_file:
    st.video(uploaded_file)  # 🎥 Display uploaded video

orig_lang = st.selectbox("🌍 Original Language of Video", list(LANGUAGES.keys()), index=0)
target_langs = st.multiselect("🌐 Translate Transcript into", ["German", "Hindi", "Spanish"])

if uploaded_file and st.button("🚀 Start Processing"):
    temp_file_path = os.path.join("temp_uploaded.mp4")
    with open(temp_file_path, "wb") as f:
        f.write(uploaded_file.read())

    st.info("⏳ Creating transcription task...")
    try:
        task_id = create_transcription(temp_file_path, LANGUAGES[orig_lang])

        with st.spinner("Processing transcription..."):
            while True:
                status, run_id = check_status(task_id)
                if status == "SUCCESS":
                    st.success(f"✅ Transcription completed! Run ID: {run_id}")
                    transcription_text = get_transcription_text(run_id)
                    st.subheader("📄 Original Transcript")
                    st.text_area("Transcript", transcription_text, height=250)
                    break
                elif status == "FAILED":
                    st.error("❌ Transcription failed.")
                    transcription_text = None
                    break
                time.sleep(5)

        # Run translations + TTS
        if transcription_text and target_langs:
            st.subheader("🌐 Translations + 🔊 Speech")
            for lang in target_langs:
                st.info(f"🔄 Translating into {lang}...")
                task_id = create_translation(transcription_text, LANGUAGES[orig_lang], LANGUAGES[lang])

                while True:
                    status, run_id = check_translation_status(task_id)
                    if status == "SUCCESS":
                        translated_text = get_translation_text(run_id)
                        st.success(f"✅ Translation into {lang} completed!")
                        st.text_area(f"📖 {lang} Translation", translated_text, height=200)

                        # ---- Run TTS for this translation ----
                        st.info(f"🔊 Generating speech for {lang}...")
                        tts_task_id = create_tts(translated_text, LANGUAGES[lang])
                        while True:
                            tts_status, tts_run_id = check_tts_status(tts_task_id)
                            if tts_status == "SUCCESS":
                                audio_path = f"{lang}_tts.flac"
                                download_audio(tts_run_id, audio_path)
                                st.audio(audio_path)
                                st.success(f"🎵 TTS completed for {lang}!")
                                break
                            elif tts_status == "FAILED":
                                st.error(f"❌ TTS failed for {lang}.")
                                break
                            time.sleep(3)
                        break

                    elif status == "FAILED":
                        st.error(f"❌ Translation into {lang} failed.")
                        break
                    time.sleep(3)

    except requests.exceptions.RequestException as e:
        st.error(f"Error: {e}")
    finally:
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)
