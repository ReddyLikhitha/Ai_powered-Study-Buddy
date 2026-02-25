
import streamlit as st
from openai import OpenAI
from pypdf import PdfReader

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="AI Study Buddy", page_icon="📚", layout="wide")

st.title("📚 AI-Powered Study Buddy")
st.markdown("Your personal AI assistant for explanations, summaries, quizzes & flashcards.")

# ---------------- API KEY ----------------
api_key = st.text_input("Enter your OpenAI API Key:", type="password")

if api_key:
    client = OpenAI(api_key=api_key)

    # ---------------- MODE ----------------
    option = st.selectbox(
        "Choose Learning Mode:",
        [
            "Explain a Topic Simply",
            "Summarize Notes",
            "Generate Quiz",
            "Generate Flashcards"
        ]
    )

    difficulty = st.selectbox(
        "Select Difficulty Level:",
        ["Easy", "Medium", "Hard"]
    )

    # ---------------- INPUT METHOD ----------------
    input_type = st.radio("Choose Input Type:", ["Type Text", "Upload PDF"])

    user_input = ""

    if input_type == "Type Text":
        user_input = st.text_area("Enter your topic or paste notes here:")

    elif input_type == "Upload PDF":
        uploaded_file = st.file_uploader("Upload your PDF", type=["pdf"])
        if uploaded_file:
            pdf_reader = PdfReader(uploaded_file)
            text = ""
            for page in pdf_reader.pages:
                if page.extract_text():
                    text += page.extract_text()
            user_input = text
            st.success("PDF loaded successfully!")

    # ---------------- GENERATE BUTTON ----------------
    if st.button("Generate Output"):

        if user_input.strip() == "":
            st.warning("Please enter or upload content.")
        else:
            with st.spinner("AI is thinking... 🤖"):

                if option == "Explain a Topic Simply":
                    prompt = f"""
Explain the following topic in {difficulty} level.
Use simple language and examples where possible.

Topic:
{user_input}
"""

                elif option == "Summarize Notes":
                    prompt = f"""
Summarize the following content in {difficulty} level.
Provide clear bullet points.

Content:
{user_input}
"""

                elif option == "Generate Quiz":
                    prompt = f"""
Create 5 multiple-choice questions in {difficulty} level.
Provide correct answers at the end.

Based on:
{user_input}
"""

                elif option == "Generate Flashcards":
                    prompt = f"""
Create 5 flashcards (Question & Answer format)
in {difficulty} level from:

{user_input}
"""

                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "system", "content": "You are an intelligent AI Study Assistant."},
                        {"role": "user", "content": prompt}
                    ]
                )

                result = response.choices[0].message.content

            st.subheader("📖 Output")
            st.write(result)

            # -------- DOWNLOAD OPTION --------
            st.download_button(
                label="Download Output",
                data=result,
                file_name="study_output.txt",
                mime="text/plain"
            )

else:
    st.info("Please enter your OpenAI API key to use the Study Buddy.")

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown("Built with ❤️ using Streamlit + Generative AI")
