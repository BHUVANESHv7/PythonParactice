
p=int(input())
n=int(input())
l=input().split()
l=list(l)


rep=[]
player=0
rule=""
for i in range(len(l)):
    player+=1
    word=l[i].lower()
    if word in rep:
        rule="REPEATED"
        print(f"Player {player} loses at turn {i+1}: {rule}")
        break
    elif len(word)<3:
        rule="TOO SHORT"
        print(f"Player {player} loses at turn {i+1}: {rule}")
        break
        
    elif i>0 and rep[-1][-1]!=word[0] :
        rule="WRONG START"
        print(f"Player {player} loses at turn {i+1}: {rule}")
        break
    if player==p:
        player=0
    rep.append(l[i])
else:
    print("No one lost. Longest word: ",max(l,key=len))
    