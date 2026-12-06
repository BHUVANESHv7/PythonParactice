
m_weight=int(input())
n=int(input())

l=list(map(int,input().split()))
count=0
sum=0
res=0
for i in l:
    sum+=i
    if sum<=m_weight:
        count+=1
        res+=i
    elif sum>m_weight:
        break
if count==n:
    print("All in ",res)
else:
    print(count,res," Waiting ",n-count)