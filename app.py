
import streamlit as st
from college_data import college_data
from ml_chatbot import get_answer

st.set_page_config(
    page_title="College Enquiry Chatbot",
    page_icon="🎓",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #f4f7fc;
}

.main-title {
    background: linear-gradient(90deg, #123c69, #2878b5);
    padding: 25px;
    border-radius: 15px;
    color: white;
    text-align: center;
    margin-bottom: 20px;
}

.main-title h1 {
    color: white;
    margin-bottom: 5px;
}

.main-title p {
    color: #e4efff;
    font-size: 16px;
}

section[data-testid="stSidebar"] {
    background-color: #e8f0fa;
}

.stChatMessage {
    border-radius: 12px;
    padding: 12px;
}

.stChatInput {
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("🎓 College Information")

st.sidebar.write(
    college_data["college_name"]
)

st.sidebar.divider()

st.sidebar.subheader("Available Enquiries")

st.sidebar.write("""
📚 Courses

🏢 Departments

👨‍🏫 HOD & Staff

🔬 Laboratories

📝 Admission

💰 Fees & Scholarship

🏠 Hostel

💼 Placement

🕒 College Timings

🚌 Transport & Bus Routes

📖 Library

🏆 Sports

🍽️ Canteen

☎️ Contact Details
""")

st.sidebar.divider()

st.sidebar.write("College Website")
st.sidebar.markdown(
    "[Visit Official Website](https://biew.ac.in)"
)

# Header
st.markdown("""
<div class="main-title">
    <h1>🎓 College Enquiry Chatbot</h1>
    <p>Bharathiyar Institute of Engineering for Women</p>
    <p>Welcome! Ask your questions and get college information.</p>
</div>
""", unsafe_allow_html=True)

# Clear Chat
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat Input
question = st.chat_input("💬 Type your college enquiry here...")

if question:

    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.write(question)

    category = get_answer(question)

    department_names = {
        "cse": "CSE",
        "aids": "AI & DS",
        "ece": "ECE",
        "mech": "MECH",
        "eee": "EEE"
    }

    if category == "courses":
        answer = "Available Courses:\n" + "\n".join(
            ["- " + course for course in college_data["courses"]]
        )

    elif category == "departments":
        answer = "Department Details:\n" + "\n".join(
            [
                "- " + details
                for details in college_data["departments"].values()
            ]
        )

    elif category in department_names:
        department = department_names[category]
        answer = college_data["departments"][department]

    elif category.startswith("hod_") or category.startswith("staff_"):
        department_code = category.split("_", 1)[1]
        department = department_names[department_code]

        if category.startswith("hod_"):
            answer = (
                f"{department} HOD: "
                + college_data["hod_staff"][department]["HOD"]
            )
        else:
            answer = (
                f"{department} Staff: "
                + college_data["hod_staff"][department]["Staff"]
            )

    elif category == "labs":
        answer = "Available Lab Details:\n" + "\n".join(
            [
                department + ": " + details
                for department, details in college_data["labs"].items()
            ]
        )

    elif category.startswith("lab_"):
        department_code = category.split("_", 1)[1]
        department = department_names[department_code]

        answer = (
            department + " Lab: "
            + college_data["labs"][department]
        )

    elif category == "contact_phone":
        answer = (
            "College Phone Number: "
            + college_data["contact"]["phone"]
            + "\nOffice Number: "
            + college_data["contact"]["office"]
        )

    elif category == "contact_email":
        answer = (
            "College Email: "
            + college_data["contact"]["email"]
        )

    elif category == "contact_website":
        answer = (
            "College Website: "
            + college_data["contact"]["website"]
        )

    elif category == "address":
        answer = (
            "College Address: "
            + college_data["address"]
        )

    elif category == "hostel_facilities":
        answer = college_data["hostel_facilities"]

    elif category == "hostel_fees":
        answer = college_data["hostel_fees"]

    elif category in college_data:
        answer = college_data[category]

    else:
        answer = "Sorry, I don't understand your question."

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    with st.chat_message("assistant"):
        st.write(answer)

# Footer
st.divider()

st.caption(
    "🎓 College Enquiry Chatbot | "
    "Powered by Python, Streamlit and Machine Learning"
)
