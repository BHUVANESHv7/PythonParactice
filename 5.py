

run=input().split()
run=list(run)
over=0
wicket=0
ball=0
score=0
over_run=0
for i in range(len(run)):
    if run[i]=='W':
        wicket+=1
        ball+=1
    elif run[i]=="Wd" or run[i]=="Nb":
        score+=1
        over_run+=1
    elif run[i].isdigit():
        score+=int(run[i])
        over_run+=int(run[i])
        ball+=1
    if ball==6:
        over+=1
        print(f"Over {over}: {over_run} runs, Score {score}/{wicket}")
        ball=0
        over_run=0
        
        
if ball>0:
    print(f"Over {over+1} ({ball} balls): {over_run} runs, Score {score}/{wicket}")
    