score = 0

multi_questions = [
    {
        "question": "What is the capital of osun state?: ",
        "options": ["a. ikeja", "b. osogbo", "c. akure"],
        "answer": "b"
    },
      {
        "question": "What is the capital of ondo state?: ",
        "options": ["a. ikeja", "b. osogbo", "c. akure"],
        "answer": "c"
    },
        {
        "question": "What is the capital of lagos state?: ",
        "options": ["a. ikeja", "b. osogbo", "c. akure"],
        "answer": "a"
    }
]


for index, multi_question in enumerate(multi_questions, start=1):
    print(f"{index}. {multi_question['question']}")
 
    
    for option in multi_question["options"]:
        print(option)
    
    user = input("What is the correct option?: ")
    
    if user.lower() == multi_question["answer"]:
        print("Correct!\n")
        score += 1
    else:
        print("Wrong!")
        print(f"The correct answer is {multi_question['answer']}\n")
print(f"Your score is {score} out of {len(multi_questions)}")
if score == len(multi_questions):
    print("Brilliant. That's perfect!")






# questions = {
#     "What is the capital of osun state?: ": "Osogbo",
#     "What is the capital of lagos state?: ": "ikeja"
# }

# print("Welcome to this quiz game.\n")

# for question, answer in questions.items():
#     userquestion = input(question)
    
#     if userquestion == answer.lower():
#         print("Correct!")
#         score += 1
#     else:
#         print("Wrong!")
#         print(f"The correct answer is {answer}")
# print(f"Your score is {score} out of {len(questions)}")