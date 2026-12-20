
LESSONS = {
    "Indian Polity": {
        "intro": """
        Indian Polity is the study of India's Constitution,
        political system, government institutions and citizens' rights.
        """,
        "definition": """
        The Constitution of India is the supreme law of the country.
        It defines the structure, powers and responsibilities
        of government institutions and citizens' rights.
        """,
        "points": [
            "The Constitution is the supreme law of India.",
            "The Constituent Assembly adopted the Constitution on 26 November 1949.",
            "The Constitution came into force on 26 January 1950.",
            "India is a sovereign, socialist, secular, democratic republic.",
            "Fundamental Rights are provided in Part III."
        ],
        "examples": [
            "Example: Article 14 provides equality before the law.",
            "Example: Article 21 protects life and personal liberty."
        ],
        "questions": [
            {
                "question": "When did the Constitution of India come into force?",
                "answer": "26 January 1950",
                "explanation": "The Constitution came into force on Republic Day, 26 January 1950."
            },
            {
                "question": "Which part of the Constitution contains Fundamental Rights?",
                "answer": "Part III",
                "explanation": "Part III covers Fundamental Rights under Articles 12 to 35."
            }
        ],
        "practice": [
            {
                "question": "When was the Indian Constitution adopted?",
                "options": [
                    "15 August 1947",
                    "26 November 1949",
                    "26 January 1950",
                    "2 October 1950"
                ],
                "answer": "26 November 1949"
            }
        ],
        "resources": [
            {
                "title": "Constitution of India - Legislative Department",
                "url": "https://legislative.gov.in/constitution-of-india/"
            }
        ]
    }
}


def get_lesson(topic):
    # Return matching lesson when available
    if topic in LESSONS:
        return LESSONS[topic]

    # Honest fallback: do not show invented lesson material
    return {
        "intro": f"Welcome to the lesson on {topic}.",
        "definition": "Detailed topic material is not yet available in the local lesson library.",
        "points": [],
        "examples": [],
        "questions": [],
        "practice": [],
        "resources": []
    }
