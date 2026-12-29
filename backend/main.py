
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import ollama
import os
from google import genai
from dotenv import load_dotenv
load_dotenv()

app = FastAPI(
    title="SkillBridge AI",
    description="AI-powered coding assessment and personalized learning platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "https://skillsbridge-wine.vercel.app",
],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to SkillBridge AI Backend!",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/questions")
def get_questions():
    questions = [
        {
            "id": 1,
            "topic": "Python Basics",
            "question": "Which keyword defines a function in Python?",
            "options": ["func", "def", "function", "define"],
            "answer": "def",
            "difficulty": "Easy"
        },
        {
            "id": 2,
            "topic": "Python Basics",
            "question": "Which symbol is used for comments in Python?",
            "options": ["//", "#", "/*", "--"],
            "answer": "#",
            "difficulty": "Easy"
        },
        {
            "id": 3,
            "topic": "Python Basics",
            "question": "Which data type stores True or False?",
            "options": ["int", "str", "bool", "float"],
            "answer": "bool",
            "difficulty": "Easy"
        },
        {
            "id": 4,
            "topic": "Python Basics",
            "question": "Which keyword starts a conditional statement?",
            "options": ["for", "if", "def", "return"],
            "answer": "if",
            "difficulty": "Easy"
        },
        {
            "id": 5,
            "topic": "Python Basics",
            "question": "Which method adds an item to the end of a list?",
            "options": ["add()", "insertEnd()", "append()", "push()"],
            "answer": "append()",
            "difficulty": "Easy"
        },
        {
            "id": 6,
            "topic": "Data Structures",
            "question": "Which data structure follows FIFO?",
            "options": ["Stack", "Queue", "Tree", "Graph"],
            "answer": "Queue",
            "difficulty": "Easy"
        },
        {
            "id": 7,
            "topic": "Data Structures",
            "question": "Which data structure follows LIFO?",
            "options": ["Queue", "Stack", "Graph", "Array"],
            "answer": "Stack",
            "difficulty": "Easy"
        },
        {
            "id": 8,
            "topic": "Data Structures",
            "question": "Which data structure stores key-value pairs in Python?",
            "options": ["List", "Tuple", "Dictionary", "Set"],
            "answer": "Dictionary",
            "difficulty": "Easy"
        },
        {
            "id": 9,
            "topic": "Data Structures",
            "question": "Which structure consists of nodes connected by edges?",
            "options": ["Array", "Graph", "Stack", "Queue"],
            "answer": "Graph",
            "difficulty": "Medium"
        },
        {
            "id": 10,
            "topic": "Algorithms",
            "question": "What is the time complexity of binary search on a sorted array?",
            "options": ["O(n)", "O(n²)", "O(log n)", "O(1)"],
            "answer": "O(log n)",
            "difficulty": "Medium"
        },
        {
            "id": 11,
            "topic": "Algorithms",
            "question": "Which algorithm repeatedly selects the smallest remaining element?",
            "options": ["Merge sort", "Selection sort", "Binary search", "DFS"],
            "answer": "Selection sort",
            "difficulty": "Easy"
        },
        {
            "id": 12,
            "topic": "Algorithms",
            "question": "What is the average time complexity of merge sort?",
            "options": ["O(n)", "O(n log n)", "O(n²)", "O(log n)"],
            "answer": "O(n log n)",
            "difficulty": "Medium"
        },
        {
            "id": 13,
            "topic": "Algorithms",
            "question": "Which algorithm explores a graph level by level?",
            "options": ["DFS", "BFS", "Binary search", "Quick sort"],
            "answer": "BFS",
            "difficulty": "Easy"
        },
        {
            "id": 14,
            "topic": "OOP",
            "question": "Which concept allows a class to inherit properties from another class?",
            "options": ["Encapsulation", "Inheritance", "Abstraction", "Compilation"],
            "answer": "Inheritance",
            "difficulty": "Easy"
        },
        {
            "id": 15,
            "topic": "OOP",
            "question": "Which concept hides internal implementation details?",
            "options": ["Abstraction", "Iteration", "Sorting", "Recursion"],
            "answer": "Abstraction",
            "difficulty": "Medium"
        },
        {
            "id": 16,
            "topic": "OOP",
            "question": "What is an instance of a class called?",
            "options": ["Method", "Object", "Package", "Loop"],
            "answer": "Object",
            "difficulty": "Easy"
        },
        {
            "id": 17,
            "topic": "DBMS",
            "question": "Which key uniquely identifies a row in a table?",
            "options": ["Foreign key", "Primary key", "Duplicate key", "Search key"],
            "answer": "Primary key",
            "difficulty": "Easy"
        },
        {
            "id": 18,
            "topic": "DBMS",
            "question": "What does SQL stand for?",
            "options": [
                "Structured Query Language",
                "Simple Question Language",
                "System Query Logic",
                "Sequential Query List"
            ],
            "answer": "Structured Query Language",
            "difficulty": "Easy"
        },
        {
            "id": 19,
            "topic": "SQL",
            "question": "Which SQL command retrieves data from a table?",
            "options": ["GET", "SELECT", "FETCHALL", "OPEN"],
            "answer": "SELECT",
            "difficulty": "Easy"
        },
        {
            "id": 20,
            "topic": "SQL",
            "question": "Which SQL clause filters rows based on a condition?",
            "options": ["ORDER BY", "WHERE", "GROUP BY", "SELECT"],
            "answer": "WHERE",
            "difficulty": "Easy"
        },
        {
            "id": 21,
            "topic": "Operating Systems",
            "question": "Which is responsible for managing computer memory?",
            "options": ["Compiler", "Operating system", "Browser", "Database"],
            "answer": "Operating system",
            "difficulty": "Easy"
        },
        {
            "id": 22,
            "topic": "Operating Systems",
            "question": "Which scheduling algorithm uses a fixed time slice?",
            "options": ["FCFS", "Round Robin", "SJF", "Priority only"],
            "answer": "Round Robin",
            "difficulty": "Medium"
        },
        {
            "id": 23,
            "topic": "Computer Networks",
            "question": "Which protocol is commonly used to access web pages securely?",
            "options": ["FTP", "HTTPS", "SMTP", "ARP"],
            "answer": "HTTPS",
            "difficulty": "Easy"
        },
        {
            "id": 24,
            "topic": "Machine Learning",
            "question": "Which type of learning uses labeled training data?",
            "options": [
                "Unsupervised learning",
                "Supervised learning",
                "Random learning",
                "Reinforcement only"
            ],
            "answer": "Supervised learning",
            "difficulty": "Easy"
        },
        {
            "id": 25,
            "topic": "Machine Learning",
            "question": "Which task predicts a continuous numerical value?",
            "options": ["Classification", "Regression", "Clustering", "Sorting"],
            "answer": "Regression",
            "difficulty": "Medium"
        }
    ]


    
    return {
    "questions": [
        {key: value for key, value in question.items() if key != "answer"}
        for question in questions
    ]
}

@app.post("/submit-assessment")
def submit_assessment(submission: dict):
    answers = submission.get("answers", {})

    correct_answers = {
        1: "def",
        2: "#",
        3: "bool",
        4: "if",
        5: "append()",
        6: "Queue",
        7: "Stack",
        8: "Dictionary",
        9: "Graph",
        10: "O(log n)",
        11: "Selection sort",
        12: "O(n log n)",
        13: "BFS",
        14: "Inheritance",
        15: "Abstraction",
        16: "Object",
        17: "Primary key",
        18: "Structured Query Language",
        19: "SELECT",
        20: "WHERE",
        21: "Operating system",
        22: "Round Robin",
        23: "HTTPS",
        24: "Supervised learning",
        25: "Regression"
    }

    question_topics = {
        1: "Python Basics",
        2: "Python Basics",
        3: "Python Basics",
        4: "Python Basics",
        5: "Python Basics",
        6: "Data Structures",
        7: "Data Structures",
        8: "Data Structures",
        9: "Data Structures",
        10: "Algorithms",
        11: "Algorithms",
        12: "Algorithms",
        13: "Algorithms",
        14: "OOP",
        15: "OOP",
        16: "OOP",
        17: "DBMS",
        18: "DBMS",
        19: "SQL",
        20: "SQL",
        21: "Operating Systems",
        22: "Operating Systems",
        23: "Computer Networks",
        24: "Machine Learning",
        25: "Machine Learning"
    }

    topic_results = {}

    for question_id, topic in question_topics.items():
        if topic not in topic_results:
            topic_results[topic] = {
                "correct": 0,
                "total": 0
            }

        topic_results[topic]["total"] += 1

        submitted_answer = answers.get(str(question_id))

        if submitted_answer is None:
            submitted_answer = answers.get(question_id)

        if submitted_answer == correct_answers[question_id]:
            topic_results[topic]["correct"] += 1

    score = sum(
        1
        for question_id, correct_answer in correct_answers.items()
        if answers.get(str(question_id), answers.get(question_id))
        == correct_answer
    )

    for topic, result in topic_results.items():
        result["accuracy"] = round(
            result["correct"] / result["total"] * 100
        )

    return {
        "score": score,
        "total": len(correct_answers),
        "topic_results": topic_results
    }

@app.post("/ai-mentor")
def ai_mentor(data: dict):
    topic = data.get("topic", "Python Basics")
    question = data.get("question", "").strip()




    if not question:
        return {"answer": "Please enter a programming question."}

    try:
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            return {"answer": "Gemini API key is not configured on the server."}

        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=(
                "You are Skill Bridge, a helpful code-debugging tutor. "
                "Give safe, clear, beginner-friendly explanations.\n\n"
                + prompt
            ),
        )

        return {"answer": response.text or "No response was generated."}

    except Exception as e:
        print("Gemini API error:", str(e))
        return {
            "answer": (
                "Unable to get an AI response. "
                "Please check the Gemini API configuration."
            )
        }


@app.post("/debug-code")
def debug_code(data: dict):
    language = data.get("language", "Python")
    code = data.get("code", "").strip()
    error_message = data.get("error_message", "").strip()

    if not code:
        return {"answer": "Please enter your code first."}

    prompt = (
        f"Review this {language} code and help debug it.\n\n"
        f"Code:\n{code}\n\n"
        f"Error message, if provided:\n{error_message or 'Not provided'}\n\n"
        "Explain the likely problem in simple language. "
        "Provide corrected code and explain the changes. "
        "If the code appears correct or the error is uncertain, say so. "
        "Do not claim that you executed the code."
    )

    
    try:
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            return {"answer": "Gemini API key is not configured on the server."}

        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=(
                "You are Skill Bridge, a helpful AI mentor for computer science "
                "students preparing for placements. Explain concepts simply, "
                "give step-by-step guidance, and provide beginner-friendly examples.\n\n"
                + prompt
            ),
        )

        return {"answer": response.text or "No response was generated."}

    except Exception as e:
        print("Gemini AI Mentor error:", str(e))
        return {
            "answer": (
                "Unable to get an AI response. "
                "Please check the Gemini API configuration."
            )
        }

    except Exception:
        return {
            "answer": (
                "Unable to connect to the AI model. "
                "Please check whether Ollama is running."
            )
        }
