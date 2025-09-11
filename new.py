#using dictionaries, loop and functions+scope

ques=[

    {"quesn":"Which big cat has the largest bite force (PSI)",
     "options":["a. Lion", "b. Tiger", "c. Jaguar", "d. Leopard"],
     "ans":"c"},

    {"quesn":"What is the most played game in the world",
     "options":["a. Minecraft", "b. Roblox", "c. CSGO", "d. Fortnite"],
     "ans":"a"},

    {"quesn":"What is the national animal of scotland",
     "options":["a. Panther", "b. Falcon", "c. Unicorn", "d. Reindeer"],
     "ans":"c"},

    {"quesn":"Which planet is the hottest in the solar system",
     "options":["a. Mercury", "b. Venus", "c. Jupiter", "d. Mars"],
     "ans":"b"},

    {"quesn":"Which element is denoted by K",
     "options":["a. Sodium", "b. Chlorine", "c. Potassium", "d. Carbon"],
     "ans":"c"},
    ]

score=0
def quiz(ques):

    global score
    for i,q in enumerate(ques, start=1):
        print(f"Q{i}) {q["quesn"]}")
        for j in q["options"]:
            print(j)
        x=input("Enter your answer: ").lower()
        while x not in ['a','b','c','d']:
            print("Inavlid input, try again")
            x=input("Enter your answer: ").lower()
        if x==q["ans"]:
            print("Correct")
            score+=1
        else:
            print("Incorrect")
    print(f"Your score is {score}/5")   
         
quiz(ques)