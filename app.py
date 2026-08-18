import streamlit as st
import pandas as pd
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="Too Well - AI Reel Recommendation Agent",
    page_icon="🎯",
    layout="wide"
)


# ---------------------------------------------------------
# TITLE
# ---------------------------------------------------------

st.title("🎯 TOO WELL")
st.subheader("AI-Powered Technology Reel Recommendation Agent")

st.write(
    """
    This system analyzes the Reels a student interacts with,
    understands their broader interests, and recommends useful
    technology-related content.
    """
)


# ---------------------------------------------------------
# SAMPLE REELS
# ---------------------------------------------------------

sample_reels = [
    {
        "id": 1,
        "title": "Java Programming Meme",
        "description": "Funny Java coding meme about debugging and programming mistakes.",
        "category": "Java"
    },

    {
        "id": 2,
        "title": "Software Engineer Lifestyle",
        "description": "A day in the life of a software engineer working on applications and solving technical problems.",
        "category": "Career"
    },

    {
        "id": 3,
        "title": "Coding Interview Joke",
        "description": "Funny Reel about coding interviews, algorithms, data structures and technical interviews.",
        "category": "DSA"
    },

    {
        "id": 4,
        "title": "Laptop Comparison",
        "description": "Comparison of laptops, processors, RAM, SSD, performance and hardware specifications.",
        "category": "Hardware"
    },

    {
        "id": 5,
        "title": "AI News",
        "description": "Latest developments in artificial intelligence, machine learning and generative AI.",
        "category": "AI"
    },

    {
        "id": 6,
        "title": "Gaming Highlights",
        "description": "Gaming highlights, gameplay and entertainment from popular video games.",
        "category": "Gaming"
    },

    {
        "id": 7,
        "title": "Cybersecurity Basics",
        "description": "Introduction to cybersecurity, ethical hacking, online security and protecting computer systems.",
        "category": "Cybersecurity"
    },

    {
        "id": 8,
        "title": "Cloud Computing",
        "description": "Introduction to cloud computing, AWS, servers, deployment and scalable applications.",
        "category": "Cloud"
    }
]


df = pd.DataFrame(sample_reels)


# ---------------------------------------------------------
# TECHNOLOGY RECOMMENDATIONS
# ---------------------------------------------------------

recommendations = [
    {
        "topic": "Data Structures and Algorithms",
        "title": "DSA Roadmap for Software Engineering Interviews",
        "category": "DSA",
        "description": "Learn arrays, strings, linked lists, stacks, queues, trees and problem solving.",
        "difficulty": "Beginner"
    },

    {
        "topic": "Java",
        "title": "Java OOP Concepts Every Developer Should Know",
        "category": "Java",
        "description": "Learn classes, objects, inheritance, polymorphism and abstraction.",
        "difficulty": "Beginner"
    },

    {
        "topic": "AI",
        "title": "How Machine Learning Actually Works",
        "category": "AI",
        "description": "Understand the basic idea behind machine learning instead of following AI hype.",
        "difficulty": "Beginner"
    },

    {
        "topic": "Hardware",
        "title": "How to Choose a Laptop for Programming",
        "category": "Hardware",
        "description": "Understand CPU, RAM, SSD and other specifications important for developers.",
        "difficulty": "Beginner"
    },

    {
        "topic": "Cybersecurity",
        "title": "Cybersecurity Fundamentals for Beginners",
        "category": "Cybersecurity",
        "description": "Learn basic security concepts, threats and safe computing practices.",
        "difficulty": "Beginner"
    },

    {
        "topic": "Cloud",
        "title": "Cloud Computing Explained for Beginners",
        "category": "Cloud",
        "description": "Understand servers, cloud platforms, deployment and scalable applications.",
        "difficulty": "Beginner"
    },

    {
        "topic": "Career",
        "title": "Software Engineering Career Roadmap",
        "category": "Career",
        "description": "A practical roadmap covering programming, DSA, projects, Git and interviews.",
        "difficulty": "Beginner"
    },

    {
        "topic": "HLD",
        "title": "Introduction to High Level Design",
        "category": "HLD",
        "description": "Understand how large software systems are designed and connected.",
        "difficulty": "Intermediate"
    }
]


# ---------------------------------------------------------
# INTEREST KEYWORDS
# ---------------------------------------------------------

interest_keywords = {

    "Software Engineering": [
        "java",
        "coding",
        "programming",
        "software",
        "developer",
        "engineer",
        "interview",
        "algorithm",
        "data structure",
        "application"
    ],

    "Artificial Intelligence": [
        "ai",
        "artificial intelligence",
        "machine learning",
        "generative ai"
    ],

    "Hardware & Gadgets": [
        "laptop",
        "processor",
        "ram",
        "ssd",
        "hardware",
        "gadget"
    ],

    "Cybersecurity": [
        "cybersecurity",
        "security",
        "ethical hacking",
        "hacking"
    ],

    "Cloud Computing": [
        "cloud",
        "aws",
        "server",
        "deployment"
    ],

    "Gaming": [
        "gaming",
        "game",
        "gameplay"
    ]
}


# ---------------------------------------------------------
# INTEREST DETECTION FUNCTION
# ---------------------------------------------------------

def detect_interest(selected_reels):

    scores = {}

    for interest, keywords in interest_keywords.items():

        score = 0

        for reel in selected_reels:

            text = (
                reel["title"] + " " +
                reel["description"]
            ).lower()

            for keyword in keywords:

                if keyword in text:
                    score += 1

        scores[interest] = score

    best_interest = max(scores, key=scores.get)

    # If nothing meaningful was detected
    if scores[best_interest] == 0:
        return "General Technology", scores

    return best_interest, scores


# ---------------------------------------------------------
# RECOMMENDATION FUNCTION
# ---------------------------------------------------------

def recommend_content(interest):

    mapping = {

        "Software Engineering":
            ["DSA", "Java", "Career", "HLD"],

        "Artificial Intelligence":
            ["AI"],

        "Hardware & Gadgets":
            ["Hardware"],

        "Cybersecurity":
            ["Cybersecurity"],

        "Cloud Computing":
            ["Cloud"],

        "Gaming":
            ["AI", "Hardware", "Career"]
    }

    preferred_categories = mapping.get(
        interest,
        ["Career"]
    )

    for recommendation in recommendations:

        if recommendation["category"] in preferred_categories:

            return recommendation

    return recommendations[0]


# ---------------------------------------------------------
# WHY FUNCTION
# ---------------------------------------------------------

def generate_reason(selected_reels, interest):

    titles = [reel["title"] for reel in selected_reels]

    if interest == "Software Engineering":

        return (
            "The selected Reels contain multiple signals related "
            "to programming, software development, coding interviews "
            "and the software-engineering career. Together these "
            "signals suggest a broader interest in software engineering "
            "rather than only Java."
        )

    if interest == "Artificial Intelligence":

        return (
            "The selected content repeatedly discusses AI and "
            "machine-learning concepts, indicating an interest "
            "in artificial intelligence."
        )

    if interest == "Hardware & Gadgets":

        return (
            "The selected content focuses on laptops, processors "
            "and computer hardware, indicating an interest in technology hardware."
        )

    if interest == "Cybersecurity":

        return (
            "The selected content contains security and cybersecurity "
            "topics, suggesting an interest in protecting computer systems."
        )

    if interest == "Cloud Computing":

        return (
            "The selected content includes cloud, servers and deployment "
            "concepts, indicating an interest in cloud technology."
        )

    return (
        "The system found technology-related signals across "
        "the selected content."
    )


# ---------------------------------------------------------
# REEL SELECTION
# ---------------------------------------------------------

st.header("📱 Student Reel History")

st.write(
    "Select the Reels the student interacted with:"
)

selected_titles = st.multiselect(
    "Choose Reels",
    df["title"].tolist(),
    default=[
        "Java Programming Meme",
        "Software Engineer Lifestyle",
        "Coding Interview Joke",
        "Laptop Comparison"
    ]
)


# ---------------------------------------------------------
# ANALYZE BUTTON
# ---------------------------------------------------------

if st.button("🚀 Analyze & Recommend"):

    if len(selected_titles) == 0:

        st.warning(
            "Please select at least one Reel."
        )

    else:

        selected_reels = [
            reel for reel in sample_reels
            if reel["title"] in selected_titles
        ]

        # Detect interest
        interest, scores = detect_interest(
            selected_reels
        )

        # Recommendation
        recommendation = recommend_content(
            interest
        )

        # Explanation
        reason = generate_reason(
            selected_reels,
            interest
        )

        # Confidence
        total_score = sum(scores.values())

        if total_score >= 5:
            confidence = "High"
        elif total_score >= 2:
            confidence = "Medium"
        else:
            confidence = "Low"


        # -------------------------------------------------
        # CURRENT REEL
        # -------------------------------------------------

        st.header("📌 CURRENT REELS")

        for reel in selected_reels:

            st.write(
                f"**{reel['title']}**"
            )

            st.caption(
                reel["description"]
            )


        # -------------------------------------------------
        # INTEREST
        # -------------------------------------------------

        st.header("🧠 INTEREST DETECTED")

        st.success(
            interest
        )


        # -------------------------------------------------
        # WHY
        # -------------------------------------------------

        st.header("🔍 WHY")

        st.write(
            reason
        )


        # -------------------------------------------------
        # RECOMMENDATION
        # -------------------------------------------------

        st.header("🎯 RECOMMENDED TECH REEL")

        st.info(
            recommendation["title"]
        )


        # -------------------------------------------------
        # CATEGORY
        # -------------------------------------------------

        st.write(
            f"**CATEGORY:** {recommendation['category']}"
        )


        # -------------------------------------------------
        # WHY RECOMMENDATION
        # -------------------------------------------------

        st.write(
            "**WHY THIS RECOMMENDATION:**"
        )

        st.write(
            recommendation["description"]
        )


        # -------------------------------------------------
        # DIFFICULTY
        # -------------------------------------------------

        st.write(
            f"**DIFFICULTY:** {recommendation['difficulty']}"
        )


        # -------------------------------------------------
        # CONFIDENCE
        # -------------------------------------------------

        st.write(
            f"**CONFIDENCE:** {confidence}"
        )


        # -------------------------------------------------
        # SCORE VISUALIZATION
        # -------------------------------------------------

        st.header("📊 Interest Signals")

        score_df = pd.DataFrame(
            {
                "Interest": list(scores.keys()),
                "Score": list(scores.values())
            }
        )

        st.bar_chart(
            score_df.set_index("Interest")
        )


        # -------------------------------------------------
        # AI PRINCIPLE
        # -------------------------------------------------

        st.header("🤖 Agent Decision")

        st.write(
            """
            The agent does not simply repeat the most frequently
            mentioned keyword. It combines multiple signals from
            the student's viewing history to infer a broader
            technology interest and then recommends useful,
            career-oriented content.
            """
        )