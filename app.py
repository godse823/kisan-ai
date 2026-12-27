
import streamlit as st
from PIL import Image
import io

st.set_page_config(
    page_title="Kisan AI - Farmer Assistant",
    page_icon="🌱",
    layout="centered"
)


st.markdown("""
<style>
.stApp {
    background-color: #F7FAF5;
}
.main-title {
    color: #174D35;
    font-size: 38px;
    font-weight: 700;
}
.subtitle {
    color: #55745F;
    font-size: 16px;
}
div.stButton > button {
    background-color: #174D35;
    color: white;
    border-radius: 10px;
    width: 100%;
    border: none;
    padding: 12px;
}
div.stButton > button:hover {
    background-color: #26764D;
    color: white;
}
</style>
""", unsafe_allow_html=True)


if "messages" not in st.session_state:
    st.session_state.messages = []


def get_agent_response(question, image):
    """
    Connect your LangChain agent here.

    question: Farmer's text query
    image: PIL Image object or None
    """



    raise NotImplementedError(
        "Connect your LangChain agent in get_agent_response()."
    )

st.markdown(
    '<div class="main-title">🌱 Kisan AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Your intelligent farming assistant. Ask questions, '
    'upload crop images and get farming guidance.'
    '</div>',
    unsafe_allow_html=True
)

st.write("")

with st.sidebar:
    st.title("🌾 Kisan AI")

    st.write("Your digital farming companion.")

    st.divider()

    st.subheader("What can I help with?")

    topics = [
        "🌱 Crop management",
        "🐛 Pest and disease identification",
        "💧 Irrigation guidance",
        "🧪 Fertilizer recommendations",
        "🌦️ Weather-related farming advice"
    ]

    for topic in topics:
        st.write(topic)

    st.divider()

    if st.button("🗑️ Clear conversation"):
        st.session_state.messages = []
        st.rerun()


# ---------- WELCOME SECTION ----------
if not st.session_state.messages:
    st.info(
        "Welcome! Ask me anything about farming "
        "or upload an image of your crop."
    )

    st.subheader("Try asking")

    examples = [
        "Why are my tomato leaves turning yellow?",
        "How often should I water wheat crops?",
        "How can I control pests in cotton?",
        "Which fertilizer is suitable for rice?"
    ]

    for example in examples:
        if st.button(example, key=example):
            st.session_state.selected_question = example
            st.rerun()


# ---------- CHAT HISTORY ----------
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message.get("image"):
            st.image(
                message["image"],
                caption="Uploaded crop image",
                width=300
            )


# ---------- USER INPUT ----------
st.divider()

st.subheader("Ask your farming question")

question = st.text_area(
    "Your question",
    value=st.session_state.pop("selected_question", ""),
    placeholder="E.g. My tomato plants have brown spots...",
    height=100
)

uploaded_file = st.file_uploader(
    "📷 Upload crop image (optional)",
    type=["jpg", "jpeg", "png"]
)

image = None

if uploaded_file:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(
        image,
        caption="Your uploaded crop image",
        width=300
    )

# ---------- SUBMIT ----------
if st.button("🌱 Ask Kisan AI"):

    if not question.strip() and image is None:
        st.warning("Please enter a question or upload an image.")

    else:
        if not question.strip():
            question = "Please examine this crop image and explain the visible problem."

        # Store user message
        st.session_state.messages.append({
            "role": "user",
            "content": question,
            "image": image
        })

        with st.spinner("Analyzing your question..."):

            try:
                response = get_agent_response(
                    question,
                    image
                )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": str(response)
                })

            except NotImplementedError as e:
                st.error(str(e))

            except Exception as e:
                st.error(f"Something went wrong: {e}")

        st.rerun()


# ---------- FOOTER ----------
st.divider()

st.caption(
    "Kisan AI | AI-powered farming assistance. "
    "Verify important agricultural decisions with experts."
)
