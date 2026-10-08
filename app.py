from flask import Flask, request, jsonify
from flask_cors import CORS

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

app = Flask(__name__)
CORS(app)


# =====================================================
# TRAINING DATA FOR AI MODEL
# =====================================================

training_texts = [

    # ================= AI / MACHINE LEARNING =================

    "python artificial intelligence machine learning deep learning",
    "python machine learning tensorflow pytorch neural networks",
    "AI artificial intelligence deep learning python",
    "machine learning data science python tensorflow",
    "deep learning neural networks python",
    "AI engineer machine learning python",
    "artificial intelligence neural networks machine learning",
    "python sklearn machine learning AI",
    "computer vision deep learning artificial intelligence",
    "natural language processing machine learning python",
    "AI models machine learning data science",
    "machine learning algorithms python deep learning",

    # ================= DATA SCIENCE =================

    "python data science pandas numpy statistics SQL",
    "data scientist python statistics machine learning",
    "python pandas numpy SQL data analytics",
    "statistics data analysis python machine learning",
    "data science SQL python pandas",
    "data scientist statistics python pandas",
    "machine learning data science python SQL",
    "data science pandas numpy visualization",
    "python statistics SQL machine learning",
    "data science analytics python numpy",
    "predictive analytics machine learning python",
    "data scientist SQL statistics pandas",

    # ================= DATA ANALYST =================

    "excel SQL data analysis statistics",
    "data analyst excel power bi SQL",
    "SQL python excel data visualization",
    "power bi tableau excel data analytics",
    "data analysis excel SQL visualization",
    "business analyst excel SQL power bi",
    "data analyst dashboards excel power bi",
    "SQL excel reporting data visualization",
    "tableau power bi data analyst",
    "excel statistics business data analysis",
    "data visualization SQL excel",
    "analytics reporting excel power bi",

    # ================= FRONTEND =================

    "HTML CSS JavaScript web development",
    "frontend developer HTML CSS JavaScript",
    "React JavaScript web development",
    "HTML CSS React frontend",
    "web design JavaScript React",
    "frontend development responsive websites",
    "JavaScript React HTML CSS",
    "web developer frontend JavaScript",
    "React responsive web design",
    "HTML CSS website development",
    "JavaScript frontend user interface",
    "frontend React web applications",

    # ================= BACKEND =================

    "python backend development Django SQL",
    "backend developer API database Python",
    "Node.js backend REST API",
    "Python Django database SQL",
    "server backend API database",
    "backend development Python Flask",
    "REST API Node.js database",
    "Django Python backend development",
    "backend developer SQL APIs",
    "server side programming Python",
    "database API backend development",
    "Python Flask REST API SQL",

    # ================= CLOUD / DEVOPS =================

    "AWS cloud DevOps Docker Kubernetes",
    "cloud computing Linux AWS",
    "DevOps Docker Kubernetes CI CD",
    "Azure cloud deployment Linux",
    "cloud engineer AWS Docker networking",
    "AWS cloud computing deployment",
    "DevOps Linux Docker CI CD",
    "Kubernetes Docker cloud engineer",
    "Azure DevOps cloud infrastructure",
    "Linux networking AWS cloud",
    "cloud deployment Docker Kubernetes",
    "CI CD DevOps AWS Linux",

    # ================= CYBERSECURITY =================

    "cybersecurity ethical hacking network security",
    "cyber security Linux penetration testing",
    "ethical hacking network security",
    "cybersecurity analyst Linux networking",
    "penetration testing security Linux",
    "cybersecurity ethical hacking tools",
    "network security cyber attack protection",
    "information security Linux ethical hacking",
    "cyber security penetration testing",
    "security analyst networking Linux",
    "ethical hacker cybersecurity networking",
    "cybersecurity vulnerability assessment",

    # ================= UI / UX DESIGN =================

    "UI UX design user interface user experience",
    "UI designer Figma visual design",
    "UX designer wireframes prototypes",
    "user experience design Figma",
    "graphic design UI UX",
    "website UI design user experience",
    "mobile app UI UX design",
    "Figma wireframe prototype design",
    "user interface visual design",
    "UX research usability design",
    "product design UI UX Figma",
    "creative design user experience"
]


training_labels = [

    # AI / ML - 12
    "AI / Machine Learning Engineer",
    "AI / Machine Learning Engineer",
    "AI / Machine Learning Engineer",
    "AI / Machine Learning Engineer",
    "AI / Machine Learning Engineer",
    "AI / Machine Learning Engineer",
    "AI / Machine Learning Engineer",
    "AI / Machine Learning Engineer",
    "AI / Machine Learning Engineer",
    "AI / Machine Learning Engineer",
    "AI / Machine Learning Engineer",
    "AI / Machine Learning Engineer",

    # Data Science - 12
    "Data Scientist",
    "Data Scientist",
    "Data Scientist",
    "Data Scientist",
    "Data Scientist",
    "Data Scientist",
    "Data Scientist",
    "Data Scientist",
    "Data Scientist",
    "Data Scientist",
    "Data Scientist",
    "Data Scientist",

    # Data Analyst - 12
    "Data Analyst",
    "Data Analyst",
    "Data Analyst",
    "Data Analyst",
    "Data Analyst",
    "Data Analyst",
    "Data Analyst",
    "Data Analyst",
    "Data Analyst",
    "Data Analyst",
    "Data Analyst",
    "Data Analyst",

    # Frontend - 12
    "Frontend Developer",
    "Frontend Developer",
    "Frontend Developer",
    "Frontend Developer",
    "Frontend Developer",
    "Frontend Developer",
    "Frontend Developer",
    "Frontend Developer",
    "Frontend Developer",
    "Frontend Developer",
    "Frontend Developer",
    "Frontend Developer",

    # Backend - 12
    "Backend Developer",
    "Backend Developer",
    "Backend Developer",
    "Backend Developer",
    "Backend Developer",
    "Backend Developer",
    "Backend Developer",
    "Backend Developer",
    "Backend Developer",
    "Backend Developer",
    "Backend Developer",
    "Backend Developer",

    # Cloud / DevOps - 12
    "Cloud / DevOps Engineer",
    "Cloud / DevOps Engineer",
    "Cloud / DevOps Engineer",
    "Cloud / DevOps Engineer",
    "Cloud / DevOps Engineer",
    "Cloud / DevOps Engineer",
    "Cloud / DevOps Engineer",
    "Cloud / DevOps Engineer",
    "Cloud / DevOps Engineer",
    "Cloud / DevOps Engineer",
    "Cloud / DevOps Engineer",
    "Cloud / DevOps Engineer",

    # Cybersecurity - 12
    "Cybersecurity Analyst",
    "Cybersecurity Analyst",
    "Cybersecurity Analyst",
    "Cybersecurity Analyst",
    "Cybersecurity Analyst",
    "Cybersecurity Analyst",
    "Cybersecurity Analyst",
    "Cybersecurity Analyst",
    "Cybersecurity Analyst",
    "Cybersecurity Analyst",
    "Cybersecurity Analyst",
    "Cybersecurity Analyst",

    # UI / UX - 12
    "UI / UX Designer",
    "UI / UX Designer",
    "UI / UX Designer",
    "UI / UX Designer",
    "UI / UX Designer",
    "UI / UX Designer",
    "UI / UX Designer",
    "UI / UX Designer",
    "UI / UX Designer",
    "UI / UX Designer",
    "UI / UX Designer",
    "UI / UX Designer"
]


# =====================================================
# CAREER INFORMATION
# =====================================================

careers = {

    "AI / Machine Learning Engineer": {
        "skills": [
            "Python",
            "Machine Learning",
            "NumPy & Pandas",
            "Deep Learning",
            "TensorFlow / PyTorch"
        ],
        "roadmap": [
            "Python",
            "NumPy & Pandas",
            "Machine Learning",
            "Deep Learning",
            "AI Projects",
            "Internship"
        ]
    },

    "Data Scientist": {
        "skills": [
            "Python",
            "Statistics",
            "Pandas & NumPy",
            "SQL",
            "Machine Learning"
        ],
        "roadmap": [
            "Python",
            "Statistics",
            "SQL",
            "Pandas & NumPy",
            "Machine Learning",
            "Projects",
            "Internship"
        ]
    },

    "Data Analyst": {
        "skills": [
            "Excel",
            "SQL",
            "Python",
            "Power BI",
            "Data Visualization"
        ],
        "roadmap": [
            "Excel",
            "SQL",
            "Python",
            "Power BI",
            "Data Visualization",
            "Projects",
            "Internship"
        ]
    },

    "Frontend Developer": {
        "skills": [
            "JavaScript",
            "React",
            "Responsive Design",
            "Git & GitHub"
        ],
        "roadmap": [
            "HTML",
            "CSS",
            "JavaScript",
            "React",
            "Projects",
            "Internship"
        ]
    },

    "Backend Developer": {
        "skills": [
            "Python / Node.js",
            "REST APIs",
            "Database Management",
            "SQL",
            "Git"
        ],
        "roadmap": [
            "Programming",
            "SQL",
            "Backend Framework",
            "REST APIs",
            "Database",
            "Projects",
            "Internship"
        ]
    },

    "Cloud / DevOps Engineer": {
        "skills": [
            "Linux",
            "AWS / Azure",
            "Docker",
            "CI/CD",
            "Networking"
        ],
        "roadmap": [
            "Linux",
            "Networking",
            "Cloud Basics",
            "AWS / Azure",
            "Docker",
            "CI/CD",
            "Cloud Projects"
        ]
    },

    "Cybersecurity Analyst": {
        "skills": [
            "Network Security",
            "Linux",
            "Ethical Hacking",
            "Cybersecurity Tools",
            "Networking"
        ],
        "roadmap": [
            "Networking",
            "Linux",
            "Cybersecurity Basics",
            "Ethical Hacking",
            "Security Tools",
            "Projects",
            "Internship"
        ]
    },

    "UI / UX Designer": {
        "skills": [
            "Figma",
            "UI Design",
            "UX Research",
            "Wireframing",
            "Prototyping"
        ],
        "roadmap": [
            "Design Basics",
            "Figma",
            "Wireframing",
            "UX Research",
            "Prototyping",
            "Projects",
            "Portfolio"
        ]
    }
}


# =====================================================
# TRAIN THE MACHINE LEARNING MODEL
# =====================================================

vectorizer = TfidfVectorizer(
    lowercase=True,
    ngram_range=(1, 2)
)

X = vectorizer.fit_transform(training_texts)

model = LogisticRegression(
    max_iter=2000
)

model.fit(X, training_labels)


# =====================================================
# HOME
# =====================================================

@app.route("/")
def home():
    return "CareerAI AI Backend is Running!"


# =====================================================
# AI CAREER RECOMMENDATION
# =====================================================

@app.route("/api/recommend", methods=["POST"])
def recommend():

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "No data received"
        }), 400


    education = str(
        data.get("education", "")
    ).lower()

    skills = str(
        data.get("skills", "")
    ).lower()

    interests = str(
        data.get("interests", "")
    ).lower()

    experience = str(
        data.get("experience", "")
    ).lower()

    location = str(
        data.get("location", "")
    ).lower()

    career_interest = str(
        data.get("careerInterest", "")
    ).lower()


    # Combine all user information
    user_text = " ".join([
        education,
        skills,
        interests,
        experience,
        location,
        career_interest
    ])


    # =================================================
    # MACHINE LEARNING PREDICTION
    # =================================================

    user_vector = vectorizer.transform([
        user_text
    ])

    prediction = model.predict(
        user_vector
    )[0]


    # =================================================
    # MODEL CONFIDENCE
    # =================================================

   # =====================================================
# MODEL CONFIDENCE + CAREER INTEREST MATCH
# =====================================================

    probabilities = model.predict_proba(
        user_vector
    )[0]

    confidence = max(probabilities)

    # Match related career interests
    interest_match = 0

    if career_interest:

        interest_groups = {
        "data science": [
            "data scientist",
            "data analyst"
        ],

        "artificial intelligence": [
            "ai / machine learning engineer"
        ],

        "web development": [
            "frontend developer",
            "backend developer"
        ],

        "software development": [
            "frontend developer",
            "backend developer"
        ],

        "cyber security": [
            "cybersecurity analyst"
        ],

        "cloud computing": [
            "cloud / devops engineer"
        ]
    }

    selected_career = career_interest.strip().lower()
    predicted_career = prediction.strip().lower()

    if selected_career in interest_groups:
        if predicted_career in interest_groups[selected_career]:
            interest_match = 1

    elif selected_career in predicted_career:
        interest_match = 1


# Final compatibility score
# 70% = AI model confidence
# 30% = career interest compatibility

    match_score = round(
     (confidence * 70) +
        (interest_match * 30)
    )

    match_score = min(match_score, 100)


    # =================================================
    # GET CAREER INFORMATION
    # =================================================

    career_info = careers[prediction]


    return jsonify({

        "career": prediction,

        "score": match_score,

        "skillsToDevelop":
            career_info["skills"],

        "roadmap":
            career_info["roadmap"],

        "education":
            education,

        "experience":
            experience,

        "location":
            location

    })


# =====================================================
# RUN SERVER
# =====================================================

if __name__ == "__main__":

    app.run(
        debug=True
    )