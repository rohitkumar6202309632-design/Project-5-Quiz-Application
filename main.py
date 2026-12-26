question = [
    {"question": "What is the capital of India?",
     "options": ["A. Delhi", "B. Mumbai",
                 "C. kolkata", "D. Chennai"],
    "answer": "A"},
{"question": "Which language is used for web development?",
 "options": ["A. python", "B. Java",
             "C. HTML", "D. C++"],
"answer": "C"},
{"question": "What does CPU stand for?",
 "options": ["A. Central Process unit",
             "B. Computer Personal Unit",
             "C. Central Processing Unit",
             "D. Control Panel Unit"],
"answer": "C"}
]
score = 0
total = len(question)
print("_____ python quiz _____")
print("Choose the correct option (A/B/C/D)")
print("___________________________________")

for i,q in enumerate(question, 1):
    print(f"\nQ{i}. {q['question']}")
    for option in q['options']:
        print(option)
    user_ans = input("Enter your answer:").upper()
    if user_ans == q['answer']:
        print("Correct!\n")
        score +=1
    else:
        print(f"Wrong!Correct answer is {q['answer']}\n")

print("_____Quiz Completed _____")
print(f"Your score: {score} out of {total}")