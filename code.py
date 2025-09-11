#using match statement

print("Hello! Welcome to a fun quiz game")
i=0
score=0
while i<5:

    match i:
        
        case 0:
            Q1="""Q1) Which big cat has the largest bite force (PSI)
                  Your options are:
                  a. Lion         b. Tiger        c. Jaguar       d. Leopard """
            x=input(Q1).lower()
            while x not in ['a','b','c','d']:
                print("invalid input, try again")
                x=input(Q1).lower()
            if x=='c':
                    print("Correct")
                    score+=1
            else:
                    print("Incorrect, the correct answer was 'c'")
        case 1:
            Q2="""Q2) What is the most played game in the world
                  Your options are:
                  a. Minecraft         b. Roblox        c. CSGO       d. Fortnite """
            x=input(Q2).lower()
            while x not in ['a','b','c','d']:
                print("invalid input, try again")
                x=input(Q2).lower()
            if x=='a':
                print("Correct")
                score+=1
            else:
                print("Incorrect, the correct answer was 'a'")
        case 2:
            Q3="""Q3) What is the national animal of scotland
                  Your options are:
                  a. Panther         b. Falcon        c. Unicorn       d. Reindeer """
            x=input(Q3).lower()
            while x not in ['a','b','c','d']:
                print("invalid input, try again")
                x=input(Q3).lower()
            if x=='c':
                print("Correct")
                score+=1
            else:
                print("Incorrect, the correct answer was 'c'")
        case 3:
            Q4="""Q4) Which planet is the hottest in the solar system
                  Your options are:
                  a. Mercury         b. Venus        c. Jupiter       d. Mars """
            x=input(Q4).lower()
            while x not in ['a','b','c','d']:
                print("invalid input, try again")
                x=input(Q4).lower()
            if x=='b':
                print("Correct")
                score+=1
            else:
                print("Incorrect, the correct answer was 'b'")
        case 4:
            Q5="""Q5) Which element is denoted by K
                  Your options are:
                  a. Sodium         b. Chlorine        c. Helium       d. Potassium """
            x=input(Q5).lower()
            while x not in ['a','b','c','d']:
                print("invalid input, try again")
                x=input(Q5).lower()
            if x=='d':
                print("Correct")
                score+=1
            else:
                print("Incorrect, the correct answer was 'd'")
    i+=1

print(f"Your score is: {score}/5")