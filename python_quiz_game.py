questions = [
    {
        "question": "What is the capital of Germany?",
        "options": ["Berlin", "Rome", "Madrid", "Paris"],
        "correct_answer": "Berlin",
    },
    {
        "question": "Name the best team in Romania",
        "options": ["Dinamo", "FCSB", "Rapid", "Craiova"],
        "correct_answer": "Dinamo",
    },
    {
        "question": "What is the capital of Italy?",
        "options": ["Berlin", "Rome", "Madrid", "Paris"],
        "correct_answer": "Rome",
    }
]
score = 0
for question in questions:
    print(question["question"])

    for index, option in enumerate(question["options"], start=1):
        print(index, option)
    answer = int(input("Your answer (1-4):"))
    selected_option = question["options"][int(answer) - 1]
    if selected_option == question["correct_answer"]:
        print("Correct!")
        score += 1
    else:
        print("Incorrect!")
print("=================================")
print("Quiz Completed")

percentage = score / len(questions) * 100
print(f"Final Score: {score}/{len(questions)}")
print(f"Succes rate: {percentage:.2f}%")