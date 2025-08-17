import streamlit as st
from rag_pipeline import extract_text_from_pdf, ask_multiple_questions
import base64

# 🔹 Function to display PDF in sidebar
def show_pdf_in_sidebar(pdf_path):
    with open(pdf_path, "rb") as f:
        base64_pdf = base64.b64encode(f.read()).decode("utf-8")
    pdf_display = f"""
    <iframe 
        src="data:application/pdf;base64,{base64_pdf}" 
        width="100%" 
        height="600" 
        type="application/pdf">
    </iframe>
    """
    st.sidebar.markdown("### 📄 Original PDF Preview")
    st.sidebar.markdown(pdf_display, unsafe_allow_html=True)

# 🔹 Page title
st.title("📄 PDF QA Assistant")

# 🔹 Upload PDF file
uploaded_file = st.file_uploader("Upload your PDF file", type="pdf")

if uploaded_file:
    # Save PDF
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    st.success("✅ PDF uploaded!")

    # Show PDF in sidebar
    show_pdf_in_sidebar("temp.pdf")

    # Extract text
    text = extract_text_from_pdf("temp.pdf")

    # 🔹 Custom Question Input
    user_question = st.text_input("💬 Ask a custom question about the PDF:")

    # 🔹 Predefined questions
    questions = [
        "Extract the title, authors, and abstract in JSON format.",
        "Summarize the methodology section.",
        "What are the conclusions and future work?",
        "List 5 keywords.",
        "Give section-wise summary."
    ]

    # 🔹 Handle user-defined or predefined logic
    if user_question:
        if st.button("🧠 Ask Custom Question"):
            custom_response = ask_multiple_questions(text, [user_question])
            st.markdown(f"### ❓ {user_question}")
            st.markdown(f"**🧠 Answer:** {custom_response[user_question]}")
    else:
        if st.button("📋 Run Predefined Q&A"):
            responses = ask_multiple_questions(text, questions)
            for q, ans in responses.items():
                st.markdown(f"### ❓ {q}")
                st.markdown(ans)
