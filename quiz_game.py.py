import json
from datetime import datetime

questions = {
    "Python": [
        {
            "question": "Who developed Python?",
            "options": ["A. James Gosling", "B. Guido van Rossum", "C. Dennis Ritchie", "D. Bjarne Stroustrup"],
            "answer": "B"
        },
        {
            "question": "Which keyword is used to define a function in Python?",
            "options": ["A. function", "B. define", "C. def", "D. func"],
            "answer": "C"
        },
        {
            "question": "What is the file extension of Python?",
            "options": ["A. .java", "B. .py", "C. .cpp", "D. .html"],
            "answer": "B"
        },
        {
            "question": "Which symbol is used for comments in Python?",
            "options": ["A. //", "B. #", "C. <!--", "D. **"],
            "answer": "B"
        }
    ],

    "DBMS": [
        {
            "question": "What does DBMS stand for?",
            "options": ["A. Database Management System", "B. Data Backup Management System", "C. Database Memory System", "D. Data Management Service"],
            "answer": "A"
        },
        {
            "question": "Which language is used to query databases?",
            "options": ["A. Java", "B. SQL", "C. Python", "D. HTML"],
            "answer": "B"
        },
        {
            "question": "Which SQL command is used to retrieve data?",
            "options": ["A. SELECT", "B. INSERT", "C. UPDATE", "D. DELETE"],
            "answer": "A"
        },
        {
            "question": "Which key uniquely identifies each record in a table?",
            "options": ["A. Foreign Key", "B. Primary Key", "C. Candidate Key", "D. Super Key"],
            "answer": "B"
        }
    ],

    "Mathematics": [
        {
            "question": "What is 12 × 8?",
            "options": ["A. 86", "B. 96", "C. 108", "D. 92"],
            "answer": "B"
        },
        {
            "question": "What is the square root of 144?",
            "options": ["A. 10", "B. 11", "C. 12", "D. 13"],
            "answer": "C"
        },
        {
            "question": "What is 25 + 35?",
            "options": ["A. 50", "B. 55", "C. 60", "D. 65"],
            "answer": "C"
        },
        {
            "question": "What is 15 × 6?",
            "options": ["A. 90", "B. 80", "C. 85", "D. 95"],
            "answer": "A"
        }
    ],

    "Science": [
        {
            "question": "What is the chemical formula of water?",
            "options": ["A. CO2", "B. H2O", "C. O2", "D. NaCl"],
            "answer": "B"
        },
        {
            "question": "Which gas do plants absorb?",
            "options": ["A. Oxygen", "B. Nitrogen", "C. Carbon Dioxide", "D. Hydrogen"],
            "answer": "C"
        },
        {
            "question": "What is the SI unit of force?",
            "options": ["A. Joule", "B. Watt", "C. Newton", "D. Pascal"],
            "answer": "C"
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["A. Earth", "B. Venus", "C. Mars", "D. Jupiter"],
            "answer": "C"
        }
    ],

    "AI": [
        {
            "question": "What does AI stand for?",
            "options": ["A. Artificial Intelligence", "B. Automated Interface", "C. Advanced Internet", "D. Artificial Integration"],
            "answer": "A"
        },
        {
            "question": "Which programming language is widely used for AI?",
            "options": ["A. Python", "B. HTML", "C. CSS", "D. SQL"],
            "answer": "A"
        },
        {
            "question": "What does ML stand for?",
            "options": ["A. Machine Learning", "B. Memory Logic", "C. Machine Logic", "D. Model Language"],
            "answer": "A"
        },
        {
            "question": "Which of these is an AI application?",
            "options": ["A. Voice Assistant", "B. Calculator", "C. Notepad", "D. Paint"],
            "answer": "A"
        }
    ]
}
print("Categories:")
for category in questions:
    print("-", category)

category = input("\nChoose a category: ")

score = 0

if category in questions:

    for q in questions[category]:
        print("\n" + q["question"])

        for option in q["options"]:
            print(option)

        answer = input("Enter your answer: ").upper()

        if answer == q["answer"]:
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

else:
    print("Invalid Category")
    exit()

print("\nYour Score:", score)

leaderboard = []

try:
    with open("leaderboard.json", "r") as file:
        leaderboard = json.load(file)

except FileNotFoundError:
    pass

name = input("Enter your name: ")

leaderboard.append({
    "Name": name,
    "Category": category,
    "Score": score,
    "Time": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
})

with open("leaderboard.json", "w") as file:
    json.dump(leaderboard, file, indent=4)

print("\nLeaderboard Saved Successfully!")
