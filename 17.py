

n=int(input())
rank=[]

for i in range(n):
    name,*mark=input().split()
    mark=list(map(int,mark))
    gcount=0
    result="PASS"
    totmark=0
    fcount=0
    
    
    for j in range(len(mark)):
        if mark[j]<30:
            fcount+=1
            result="FAIL"
            totmark+=mark[j]
        elif 30<=mark[j]<35:
            if gcount<1 and result=="PASS":
                mark[j]=35
                gcount+=1
                if result=="PASS":
                    result="PASS (Grace)"
            else:
                result="FAIL"
            totmark+=mark[j]
        else:
            totmark+=mark[j]
        
    print(f"{name}: Total {totmark}, {result}")
    if result!="FAIL":
        rank.append([name,totmark])
top=max(rank,key=lambda x:x[1])
print("Topper: ",top[0])       
    