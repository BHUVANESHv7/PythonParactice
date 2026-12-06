

n,b=map(int,input().split())
l=list(map(int,input().split()))

res=[]
for i in range(n):
    sum=0
    for j in range(i,n):
        sum+=l[j]
        if sum==b:
            res.append(l[i:j+1])
if res==[]:
    print("No streak")
else:
    m=0
    for i in res:
       if m<len(i):
           m=len(i)
    print(len(res),m)
    
res