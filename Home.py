# import streamlit as st

# st.set_page_config(page_title="Video Localization", page_icon="🌍", layout="wide")

# st.sidebar.title("📌 Navigation")
# st.sidebar.info("Use the sidebar to switch between **Localize Video** and **Dub Video**")

# st.title("🌍 Video Localization ")
# st.markdown("""
# This tool lets you:  
# 1. **Localize Video** → Upload video, transcribe + translate.  
# 2. **Dub Video** → Upload video, choose dubbing language, get dubbed version.  
# """)


import streamlit as st

# Page Config
st.set_page_config(
    page_title="Localize Video",
    page_icon="🌍",
    layout="wide"
)

# Inject Custom CSS
st.markdown("""
    <style>
        /* Background gradient */
        .stApp {
            background: linear-gradient(135deg, #1e3c72, #2a5298);
            color: white;
        }
        /* Title Styling */
        .title {
            font-size: 3rem;
            font-weight: 800;
            text-align: center;
            color: #ffffff;
            margin-bottom: 10px;
        }
        .subtitle {
            font-size: 1.2rem;
            text-align: center;
            margin-bottom: 30px;
            color: #e0e0e0;
        }
        /* Card Styling */
        .card {
            background: rgba(255,255,255,0.08);
            border-radius: 20px;
            padding: 30px;
            text-align: center;
            transition: transform 0.2s ease-in-out;
            box-shadow: 0px 4px 15px rgba(0,0,0,0.3);
        }
        .card:hover {
            transform: translateY(-8px);
            background: rgba(255,255,255,0.12);
        }
        .card h3 {
            color: #ffffff;
            margin-bottom: 10px;
        }
        .card p {
            color: #dcdcdc;
            font-size: 0.95rem;
        }
        /* Centering */
        .container {
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 30px;
            margin-top: 40px;
        }
    </style>
""", unsafe_allow_html=True)

# Title Section
st.markdown("<div class='title'>🌍 Localize Video</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Your one-stop tool for Video Transcription, Translation & Dubbing</div>", unsafe_allow_html=True)

# Cards Section
st.markdown("<div class='container'>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
        <div class="card">
            <h3>🎬 Localization</h3>
            <p>Upload a video, transcribe it, and translate into multiple languages with text & speech output.</p>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class="card">
            <h3>🎤 Dubbing</h3>
            <p>Convert your translated text into synchronized voiceover for your videos. (Coming Soon 🚀)</p>
        </div>
    """, unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("<p style='text-align:center; color:#b0b0b0;'>Made with ❤️ using Streamlit</p>", unsafe_allow_html=True)


# import streamlit as st

# # Page Config
# st.set_page_config(
#     page_title="Localize Video",
#     page_icon="🌍",
#     layout="wide"
# )

# # Inject Custom CSS
# st.markdown("""
#     <style>
#         /* Background gradient - Lighter */
#         .stApp {
#             background: linear-gradient(135deg, #e0f7fa, #ffffff);
#             color: #333333;
#         }
#         /* Title Styling */
#         .title {
#             font-size: 3rem;
#             font-weight: 800;
#             text-align: center;
#             color: #1e3c72;
#             margin-bottom: 10px;
#         }
#         .subtitle {
#             font-size: 1.2rem;
#             text-align: center;
#             margin-bottom: 30px;
#             color: #444444;
#         }
#         /* Card Styling */
#         .card {
#             background: rgba(255,255,255,0.8);
#             border-radius: 20px;
#             padding: 30px;
#             text-align: center;
#             transition: transform 0.2s ease-in-out;
#             box-shadow: 0px 4px 15px rgba(0,0,0,0.15);
#         }
#         .card:hover {
#             transform: translateY(-8px);
#             background: rgba(255,255,255,1);
#         }
#         .card h3 {
#             color: #1e3c72;
#             margin-bottom: 10px;
#         }
#         .card p {
#             color: #333333;
#             font-size: 0.95rem;
#         }
#         /* Centering */
#         .container {
#             display: flex;
#             justify-content: center;
#             align-items: center;
#             gap: 30px;
#             margin-top: 40px;
#         }
#     </style>
# """, unsafe_allow_html=True)

# # Title Section
# st.markdown("<div class='title'>🌍 Localize Video</div>", unsafe_allow_html=True)
# st.markdown("<div class='subtitle'>Your one-stop tool for Video Transcription, Translation & Dubbing</div>", unsafe_allow_html=True)

# # Cards Section
# st.markdown("<div class='container'>", unsafe_allow_html=True)

# col1, col2 = st.columns(2)

# with col1:
#     if st.button("🎬 Go to Localization", use_container_width=True):
#         st.switch_page("pages/Localization.py")

# with col2:
#     if st.button("🎤 Go to Dubbing", use_container_width=True):
#         st.switch_page("pages/Dubbing.py")

# st.markdown("</div>", unsafe_allow_html=True)

# # Footer
# st.markdown("---")
# st.markdown("<p style='text-align:center; color:#555;'>Made with ❤️ using Streamlit</p>", unsafe_allow_html=True)


# import streamlit as st
# from streamlit_extras.switch_page_button import switch_page

# # Hide sidebar completely
# hide_sidebar_style = """
#     <style>
#         [data-testid="stSidebar"] {display: none;}
#     </style>
# """
# st.markdown(hide_sidebar_style, unsafe_allow_html=True)

# # Page config
# st.set_page_config(page_title="Localize Video", layout="wide")

# # Background color light
# st.markdown(
#     """
#     <style>
#         .stApp {
#             background-color: #f9f9f9;
#         }
#     </style>
#     """,
#     unsafe_allow_html=True
# )

# # Centered title
# st.markdown(
#     "<h1 style='text-align: center; color: #333;'>🌍 Localize Video</h1>",
#     unsafe_allow_html=True,
# )

# st.write("")

# # Buttons in two columns
# col1, col2 = st.columns(2)

# with col1:
#     if st.button("🎬 Go to Localization", use_container_width=True):
#         switch_page("Localization")

# with col2:
#     if st.button("🎤 Go to Dubbing", use_container_width=True):
#         switch_page("Dubbing")
