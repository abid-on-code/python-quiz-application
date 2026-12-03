questions = [
    {
        "question": "Which keyword defines a function in Python?",
        "options": ["1. function", "2. def", "3. fun", "4. define"],
        "answer": "2"
    },
    {
        "question": "Which data structure stores key-value pairs?",
        "options": ["1. List", "2. String", "3. Dictionary", "4. Integer"],
        "answer": "3"
    },
    {
        "question": "Which loop is used to iterate over a sequence?",
        "options": ["1. for", "2. if", "3. def", "4. return"],
        "answer": "1"
    },
    {
        "question": "What is the result of 10 % 3?",
        "options": ["1. 3", "2. 1", "3. 0", "4. 10"],
        "answer": "2"
    },
    {
        "question": "Which statement is used for a decision?",
        "options": ["1. append", "2. return", "3. if", "4. sort"],
        "answer": "3"
    }
]

def start_quiz():
    score = 0
    for item in questions:
        print("\n" + item["question"])
        for option in item["options"]:
            print(option)
        answer = input("Your answer (1-4): ")
        if answer == item["answer"]:
            print("Correct!")
            score += 1
        else:
            print("Incorrect.")
    print("\nFinal score:", score, "out of", len(questions))

while True:
    print("\nQUIZ APPLICATION")
    print("1. Start quiz")
    print("2. View question count")
    print("3. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        start_quiz()
    elif choice == "2":
        print("Total questions:", len(questions))
    elif choice == "3":
        break
    else:
        print("Invalid choice.")
