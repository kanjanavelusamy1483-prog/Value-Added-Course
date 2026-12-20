
EXAMS = {
    "TNPSC Group 4": {
        "name": "TNPSC Group 4",
        "conducting_body": "Tamil Nadu Public Service Commission",
        "qualification": "SSLC standard (post-specific conditions apply)",
        "stages": ["Single Written Examination"],
        "official_url": "https://www.tnpsc.gov.in/English/Syllabus.html",
        "subjects": {
            "Tamil Eligibility-cum-Scoring Test": [
                "Tamil Grammar",
                "Tamil Vocabulary",
                "Writing Skills",
                "Proverbs",
                "Literature",
                "Authors and Their Works",
                "Comprehension",
                "Tamil Cultural and Literary History"
            ],
            "General Studies": [
                "General Science",
                "Physics",
                "Chemistry",
                "Biology",
                "Geography of India",
                "Geography of Tamil Nadu",
                "Indian History",
                "Indian National Movement",
                "Indian Culture",
                "Indian Polity",
                "Indian Constitution",
                "Indian Economy",
                "Development Administration in Tamil Nadu",
                "Tamil Nadu History and Culture",
                "Social Reform Movements",
                "Current Affairs"
            ],
            "Aptitude and Mental Ability": [
                "Simplification",
                "Percentage",
                "Ratio and Proportion",
                "HCF and LCM",
                "Simple Interest",
                "Compound Interest",
                "Area and Volume",
                "Time and Work",
                "Logical Reasoning",
                "Puzzles",
                "Number Series",
                "Visual Reasoning"
            ]
        }
    },

    "SBI Clerk": {
        "name": "SBI Clerk",
        "conducting_body": "State Bank of India",
        "qualification": "Graduation (check latest notification)",
        "stages": ["Preliminary Examination", "Main Examination", "Local Language Test"],
        "official_url": "https://sbi.bank.in/web/careers/current-openings",
        "subjects": {
            "English Language": [
                "Reading Comprehension",
                "Cloze Test",
                "Error Detection",
                "Sentence Improvement",
                "Fill in the Blanks",
                "Para Jumbles",
                "Vocabulary",
                "Grammar"
            ],
            "Numerical Ability": [
                "Number System",
                "Simplification",
                "Approximation",
                "Percentage",
                "Ratio and Proportion",
                "Average",
                "Profit and Loss",
                "Simple and Compound Interest",
                "Time and Work",
                "Time Speed and Distance",
                "Data Interpretation"
            ],
            "Reasoning Ability": [
                "Puzzles",
                "Seating Arrangement",
                "Syllogism",
                "Inequality",
                "Coding and Decoding",
                "Blood Relations",
                "Direction Sense",
                "Alphanumeric Series",
                "Order and Ranking"
            ],
            "General and Financial Awareness": [
                "Current Affairs",
                "Banking Awareness",
                "Indian Financial System",
                "Reserve Bank of India",
                "Government Schemes",
                "Financial Institutions",
                "Important Banking Terms"
            ],
            "Computer Aptitude": [
                "Computer Fundamentals",
                "Hardware and Software",
                "Operating Systems",
                "Internet Basics",
                "Networking",
                "MS Office",
                "Computer Security"
            ]
        }
    },

    "SSC CGL": {
        "name": "SSC CGL",
        "conducting_body": "Staff Selection Commission",
        "qualification": "Graduation (post-specific conditions apply)",
        "stages": ["Tier-I", "Tier-II"],
        "official_url": "https://ssc.gov.in/",
        "subjects": {
            "General Intelligence and Reasoning": [
                "Analogy",
                "Classification",
                "Series",
                "Coding and Decoding",
                "Blood Relations",
                "Direction and Distance",
                "Syllogism",
                "Venn Diagrams",
                "Statement and Conclusion",
                "Non-Verbal Reasoning"
            ],
            "General Awareness": [
                "Indian History",
                "Indian Geography",
                "Indian Polity",
                "Indian Economy",
                "General Science",
                "Environment",
                "Art and Culture",
                "Current Affairs"
            ],
            "Quantitative Aptitude": [
                "Number System",
                "Percentage",
                "Ratio and Proportion",
                "Average",
                "Profit and Loss",
                "Simple and Compound Interest",
                "Time and Work",
                "Time Speed and Distance",
                "Algebra",
                "Geometry",
                "Mensuration",
                "Trigonometry",
                "Data Interpretation"
            ],
            "English Comprehension": [
                "Reading Comprehension",
                "Vocabulary",
                "Grammar",
                "Error Detection",
                "Sentence Improvement",
                "Synonyms and Antonyms",
                "Idioms and Phrases",
                "Cloze Test",
                "Active and Passive Voice",
                "Direct and Indirect Speech"
            ]
        }
    },

    "UPSC": {
        "name": "UPSC Civil Services",
        "conducting_body": "Union Public Service Commission",
        "qualification": "Graduation (check latest notification)",
        "stages": ["Preliminary Examination", "Main Examination", "Interview"],
        "official_url": "https://upsc.gov.in/",
        "subjects": {
            "Prelims General Studies Paper I": [
                "Current Events",
                "Indian History",
                "Indian National Movement",
                "Indian and World Geography",
                "Indian Polity",
                "Constitution",
                "Governance",
                "Indian Economy",
                "Social Development",
                "Environment and Ecology",
                "Biodiversity",
                "Climate Change",
                "General Science"
            ],
            "Prelims CSAT Paper II": [
                "Comprehension",
                "Interpersonal Skills",
                "Logical Reasoning",
                "Analytical Ability",
                "Decision Making",
                "Problem Solving",
                "General Mental Ability",
                "Basic Numeracy",
                "Data Interpretation"
            ],
            "Mains General Studies I": [
                "Indian Heritage and Culture",
                "Modern Indian History",
                "World History",
                "Indian Society",
                "Physical Geography",
                "Human Geography",
                "World Geography"
            ],
            "Mains General Studies II": [
                "Indian Constitution",
                "Governance",
                "Polity",
                "Social Justice",
                "International Relations"
            ],
            "Mains General Studies III": [
                "Indian Economy",
                "Agriculture",
                "Science and Technology",
                "Environment",
                "Biodiversity",
                "Disaster Management",
                "Internal Security"
            ],
            "Mains General Studies IV": [
                "Ethics",
                "Integrity",
                "Aptitude",
                "Emotional Intelligence",
                "Public Service Values",
                "Probity in Governance",
                "Case Studies"
            ],
            "Mains Other Papers": [
                "Essay",
                "English Qualifying Paper",
                "Indian Language Qualifying Paper",
                "Optional Subject Paper I",
                "Optional Subject Paper II"
            ]
        }
    }
}


def get_exams():
    return EXAMS


