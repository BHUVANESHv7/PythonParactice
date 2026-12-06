

n=int(input())
tot=0
for i in range(n):
    name,start,end=input().split()
    start=int(start)
    end=int(end)
    
    totdays=end-start
    fine=0
    if totdays>0:
        for j in range(1,totdays+1):
                if 15<=j<=21:
                    fine+=2
                elif j>=22:
                    fine+=5
        if fine >100:
            fine=100    
        print(f"{name}: {totdays} days, fine {fine}")
    else:
        print(name,": INVALID")
        
    tot+=fine
print("Collected:",tot)            