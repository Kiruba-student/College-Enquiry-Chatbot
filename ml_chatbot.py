
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

questions = [
    "What courses are available?",
    "Which courses do you offer?",
    "What departments are available?",
    "List all branches",
    "What is the college fees?",
    "How much is the fee?",
    "Tell me about admission",
    "How can I join the college?",
    "Is hostel available?",
    "Do you have hostel facilities?",

    "Tell me about scholarship",
    "What scholarships are available?",
    "Who is eligible for scholarship?",
    "How can I apply for scholarship?",
    "Is government scholarship available?",

    "What about placement?",
    "What are the placement opportunities?",
    "Which companies visit the college?",
    "What is the highest salary package?",
    "What is the placement percentage?",
    "Is placement training available?",
    "Tell me about campus placement",

    "What are the college timings?",
    "What time does the college open?",
    "What are the working hours?",
    "Is transport available?",
    "Does the college provide bus facilities?",
    "What are the bus routes?",
    "Which areas do college buses cover?",
    "Tell me about library facilities",
    "What books are available in the library?",
    "What sports facilities are available?",
    "What games are available?",
    "Is canteen available?",
    "Tell me about canteen facilities",

    "Tell me about CSE",
    "What is Computer Science Engineering?",
    "Tell me about AI and Data Science",
    "What is Artificial Intelligence?",
    "Tell me about ECE",
    "What is Electronics and Communication?",
    "Tell me about Mechanical",
    "What is Mechanical Engineering?",
    "Tell me about EEE",
    "What is Electrical and Electronics Engineering?",

    "Who is the HOD of CSE?",
    "Tell me about CSE staff",
    "Who is the HOD of AI and DS?",
    "Tell me about AI and DS staff",
    "Who is the HOD of ECE?",
    "Tell me about ECE staff",
    "Who is the HOD of Mechanical?",
    "Tell me about Mechanical staff",
    "Who is the HOD of EEE?",
    "Tell me about EEE staff",

    "What labs are available?",
    "Tell me about CSE labs",
    "What are the AI and DS labs?",
    "Tell me about ECE labs",
    "What are Mechanical labs?",
    "Tell me about EEE labs",

    "What is the college contact number?",
    "What is the college phone number?",
    "What is the college email address?",
    "What is the college website?",

    "Where is the college located?",
    "What is the college address?",
    "How can I reach the college?",

    "What is the admission process?",
    "How can I apply for admission?",
    "What is the eligibility for admission?",
    "What documents are required for admission?",
    "Which documents should I submit?",

    "What hostel facilities are available?",
    "Tell me about hostel facilities",
    "What is the hostel fee?",
    "How much is the hostel fee?"
]

answers = [
    "courses", "courses",
    "departments", "departments",
    "fees", "fees",
    "admission", "admission",
    "hostel", "hostel",

    "scholarship",
    "scholarship",
    "scholarship",
    "scholarship",
    "scholarship",

    "placement",
    "placement",
    "placement",
    "placement",
    "placement",
    "placement",
    "placement",

    "college_timings",
    "college_timings",
    "college_timings",
    "transport",
    "transport",
    "bus_routes",
    "bus_routes",
    "library",
    "library",
    "sports",
    "sports",
    "canteen",
    "canteen",

    "cse", "cse",
    "aids", "aids",
    "ece", "ece",
    "mech", "mech",
    "eee", "eee",

    "hod_cse", "staff_cse",
    "hod_aids", "staff_aids",
    "hod_ece", "staff_ece",
    "hod_mech", "staff_mech",
    "hod_eee", "staff_eee",

    "labs",
    "lab_cse",
    "lab_aids",
    "lab_ece",
    "lab_mech",
    "lab_eee",

    "contact_phone",
    "contact_phone",
    "contact_email",
    "contact_website",

    "address",
    "address",
    "address",

    "admission",
    "application",
    "eligibility",
    "documents",
    "documents",

    "hostel_facilities",
    "hostel_facilities",
    "hostel_fees",
    "hostel_fees"
]

vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)

def get_answer(user_question):
    user_vector = vectorizer.transform([user_question])

    similarity = cosine_similarity(
        user_vector, question_vectors
    )

    best_match = similarity.argmax()

    if similarity[0][best_match] < 0.15:
        return "unknown"

    return answers[best_match]
