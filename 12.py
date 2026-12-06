
n=int(input())
s=input().split()

max=0
res=[]
for i in range(n):
    ss=set()
    temp=[]
    for j in range(i,n):
        song=s[j].lower()
        
        if song in ss:
            break
        ss.add(song)
        temp.append(s[j])
    if max<len(temp):
        max=len(temp)
        res=temp
        
print(max)
print(*res)