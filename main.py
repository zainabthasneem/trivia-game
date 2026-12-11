
# we need a list of questions
# stores the answer
# user randomly picks question
# ask the question
# see if they are correct
# keeps track of the score
# reveal their final score

#1.list of questions
questions = [
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Earth", "Mars", "Jupiter", "Venus"],
        "answer": "Mars"
    },
    {
        "question": "What is the capital of France?",
        "options": ["London", "Paris", "Rome", "Berlin"],
        "answer": "Paris"
    },
    {
        "question": "How many continents are there?",
        "options": ["5", "6", "7", "8"],
        "answer": "7"
    },
    {
        "question": "Which is the largest ocean in the world?",
        "options": ["Atlantic", "Indian", "Arctic", "Pacific"],
        "answer": "Pacific"
    },
    {
        "question": "Who invented the telephone?",
        "options": ["Thomas Edison", "Alexander Graham Bell", "Newton", "Einstein"],
        "answer": "Alexander Graham Bell"
    },
    {
        "question": "What is the chemical symbol for gold?",
        "options": ["Ag", "Au", "Fe", "Go"],
        "answer": "Au"
    },
    {
        "question": "Which animal is known as the King of the Jungle?",
        "options": ["Tiger", "Elephant", "Lion", "Leopard"],
        "answer": "Lion"
    },
    {
        "question": "How many sides does a hexagon have?",
        "options": ["5", "6", "7", "8"],
        "answer": "6"
    },
    {
        "question": "Which is the fastest land animal?",
        "options": ["Lion", "Cheetah", "Horse", "Deer"],
        "answer": "Cheetah"
    },
    {
        "question": "Which language is primarily used for web page structure?",
        "options": ["Python", "HTML", "C++", "Java"],
        "answer": "HTML"
    }
]

score = 0
correct = 0
wrong = 0

try:
    #now we have to ask each qs
    for question in questions:
        print(question["question"])

        for i, option in enumerate(question["options"], start=1):
            print(i, option)

        answer = input("enter your answer:")

        if question["options"][int(answer)-1] == question["answer"]:
            print("correct answer")
            score = score + 1
            correct += 1

        else:
            print("wrong")
            score = score + 0
            wrong += 1

except IndexError:
    print("That position doesn't exist!")

except ValueError:
    print("Please enter a valid number!")

print("total score is:", score)
print("correct=", correct)
print("wrong=", wrong)
