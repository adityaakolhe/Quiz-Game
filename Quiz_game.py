Questions = {
    "tesla is a company that makes what?": "electric car",
    "What is the full form of RAM?": "random access memory",
    "What is 6*7?": "42",
    "What is 50/25?": "2",
    "What is the capital of USA?": "washington dc",
    "What is the full form of CPU?": "central processing unit",
    "What is the capital of India?": "delhi"
}

score = 0

for question in Questions:
    print("\n---------------------")
    print(question)

    answer = input("Answer: ").lower()

    if answer == Questions[question]:
        print("Correct")
        score += 1
    else:
        print("Incorrect")

print("\nYour score is:", score)