
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

questions = [
    "What courses are available?",
    "Which courses do you offer?",
    "What departments are available?",
    "What is the college fees?",
    "How much is the fee?",
    "Tell me about admission",
    "How can I join the college?",
    "Is hostel available?",
    "Tell me about scholarship",
    "What about placement?",
    "What are the college timings?",
    "Is transport available?",
    "What are the bus routes?",
    "Tell me about library facilities",
    "What sports facilities are available?",
    "Is canteen available?",
    "Tell me about CSE",
    "Tell me about AI and Data Science",
    "Tell me about ECE",
    "Tell me about Mechanical",
    "Tell me about EEE",
    "Who is the HOD of CSE?",
    "Who is the HOD of AI and DS?",
    "Who is the HOD of ECE?",
    "Who is the HOD of Mechanical?",
    "Who is the HOD of EEE?",
    "What labs are available?",
    "What is the college contact number?",
    "What is the college email address?",
    "What is the college website?",
    "Where is the college located?",
    "What is the admission process?",
    "What is the eligibility for admission?",
    "What documents are required for admission?",
    "What is the hostel fee?"
]

answers = [
    "courses", "courses",
    "departments",
    "fees", "fees",
    "admission", "admission",
    "hostel",
    "scholarship",
    "placement",
    "college_timings",
    "transport",
    "bus_routes",
    "library",
    "sports",
    "canteen",
    "cse",
    "aids",
    "ece",
    "mech",
    "eee",
    "hod_cse",
    "hod_aids",
    "hod_ece",
    "hod_mech",
    "hod_eee",
    "labs",
    "contact_phone",
    "contact_email",
    "contact_website",
    "address",
    "admission",
    "eligibility",
    "documents",
    "hostel_fees"
]

vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)


def get_answer(user_question):

    normalized = " ".join(
        user_question.lower().strip().split()
    )

    # Greeting
    greetings = [
        "hi", "hello", "hey", "hai",
        "hii", "heyy",
        "good morning",
        "good afternoon",
        "good evening"
    ]

    if normalized in greetings:
        return "greeting"

    # Thank you
    if normalized in [
        "thank you", "thanks", "thank u",
        "thankyou", "thank you so much"
    ]:
        return "thanks"

    # Goodbye
    if normalized in [
        "bye", "goodbye",
        "see you", "see you later"
    ]:
        return "goodbye"

    # How are you
    if normalized in [
        "how are you", "how r u"
    ]:
        return "how_are_you"

    # Machine Learning
    user_vector = vectorizer.transform([normalized])

    similarity = cosine_similarity(
        user_vector,
        question_vectors
    )

    best_match = similarity.argmax()

    if similarity[0][best_match] < 0.15:
        return "unknown"

    return answers[best_match]
