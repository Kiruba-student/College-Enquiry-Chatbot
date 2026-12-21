
import streamlit as st
from college_data import college_data
from ml_chatbot import get_answer

# Page Configuration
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
</style>
""", unsafe_allow_html=True)


# Sidebar
st.sidebar.title("🎓 College Information")

st.sidebar.write(college_data["college_name"])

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


# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []


# Clear Chat
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()


# Display Previous Messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


# Chat Input
question = st.chat_input(
    "💬 Type your college enquiry here..."
)


# Process User Question
if question:

    # Display User Message
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    # Get ML Chatbot Answer
    category = get_answer(question)

    department_names = {
        "cse": "CSE",
        "aids": "AI & DS",
        "ece": "ECE",
        "mech": "MECH",
        "eee": "EEE"
    }

    # Greeting
    if category == "greeting":
        answer = (
            "Hello! Welcome to Bharathiyar Institute of "
            "Engineering for Women. 😊\n\n"
            "How can I help you?"
        )

    # Thank You
    elif category == "thanks":
        answer = (
            "You're welcome! 😊\n\n"
            "Feel free to ask any college-related questions."
        )

    # Goodbye
    elif category == "goodbye":
        answer = (
            "Thank you for visiting Bharathiyar Institute "
            "of Engineering for Women. Goodbye! 👋"
        )

    # How Are You
    elif category == "how_are_you":
        answer = (
            "I'm doing great! 😊\n\n"
            "I'm here to help you with college information. "
            "What would you like to know?"
        )

    # Unknown Question
    elif category == "unknown":
        answer = (
            "Sorry, I can help you with college-related "
            "questions only. 😊\n\n"
            "Please ask me about courses, fees, admission, "
            "departments, scholarship, hostel, placements "
            "and other college facilities."
        )

    # Courses
    elif category == "courses":
        answer = "Available Courses:\n" + "\n".join(
            ["- " + course for course in college_data["courses"]]
        )

    # Departments
    elif category == "departments":
        answer = "Department Details:\n" + "\n".join(
            [
                "- " + details
                for details in college_data["departments"].values()
            ]
        )

    # Individual Department
    elif category in department_names:
        department = department_names[category]
        answer = college_data["departments"][department]

    # HOD and Staff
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

    # All Labs
    elif category == "labs":
        answer = "Available Lab Details:\n" + "\n".join(
            [
                department + ": " + details
                for department, details in college_data["labs"].items()
            ]
        )

    # Individual Lab
    elif category.startswith("lab_"):

        department_code = category.split("_", 1)[1]
        department = department_names[department_code]

        answer = (
            department + " Lab: "
            + college_data["labs"][department]
        )

    # Contact Phone
    elif category == "contact_phone":
        answer = (
            "College Phone Number: "
            + college_data["contact"]["phone"]
            + "\nOffice Number: "
            + college_data["contact"]["office"]
        )

    # Contact Email
    elif category == "contact_email":
        answer = (
            "College Email: "
            + college_data["contact"]["email"]
        )

    # Website
    elif category == "contact_website":
        answer = (
            "College Website: "
            + college_data["contact"]["website"]
        )

    # Address
    elif category == "address":
        answer = (
            "College Address: "
            + college_data["address"]
        )

    # Hostel Facilities
    elif category == "hostel_facilities":
        answer = college_data["hostel_facilities"]

    # Hostel Fees
    elif category == "hostel_fees":
        answer = college_data["hostel_fees"]

    # Other College Information
    elif category in college_data:
        answer = college_data[category]

    # Default
    else:
        answer = (
            "Sorry, I can help you with college-related "
            "questions only."
        )

    # Save Assistant Response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    # Display Assistant Response
    with st.chat_message("assistant"):
        st.write(answer)


# Footer
st.divider()

st.caption(
    "🎓 College Enquiry Chatbot | "
    "Powered by Python, Streamlit and Machine Learning"
)
