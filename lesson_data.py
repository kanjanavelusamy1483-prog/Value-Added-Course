LESSONS = {
    "Indian Polity": {
        "intro": "Learn the basics of Indian Polity.",
        "definition": "Indian Polity is the study of the Constitution, government, political institutions and administration of India.",
        "points": [
            "The Indian Constitution came into effect on 26 January 1950.",
            "India is a Sovereign, Socialist, Secular, Democratic Republic.",
            "The President is the constitutional head of India.",
            "The Prime Minister heads the Union Council of Ministers.",
            "Parliament consists of the President, Lok Sabha and Rajya Sabha."
        ],
        "examples": [
            "Lok Sabha is the lower house of Parliament.",
            "Rajya Sabha is the upper house of Parliament."
        ],
        "questions": [
            {
                "question": "When did the Indian Constitution come into force?",
                "answer": "26 January 1950.",
                "explanation": "India celebrates Republic Day on 26 January every year."
            }
        ],
        "practice": [
            {
                "question": "Who is the constitutional head of India?",
                "options": [
                    "Prime Minister",
                    "President",
                    "Chief Minister",
                    "Governor"
                ],
                "answer": "President"
            }
        ],
        "resources": [
            {
                "title": "Indian Constitution - India Code",
                "url": "https://www.indiacode.nic.in/"
            }
        ]
    }
}


def get_lesson(topic):
    return LESSONS.get(topic, {
        "intro": f"Welcome to {topic}.",
        "definition": "Detailed lesson material is being prepared.",
        "points": [],
        "examples": [],
        "questions": [],
        "practice": [],
        "resources": []
    })