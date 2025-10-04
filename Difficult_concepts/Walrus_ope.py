#Using walrus operator
# problem Writing a program for students scores.
scores =[]
while (score:= input("What's your score:")) != "stop":
    try:
        int(score)
        scores.append(score)
        print("The max score is", max(scores))
        
        

    except ValueError:
        pass
   