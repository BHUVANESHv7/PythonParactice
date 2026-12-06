
n=int(input())
l=list(map(int,input().split()))

s=set(l)
abs=[]
proxy=0

for i in range(1,n+1):
    if i not in s:
        abs.append(i)
        proxy+=1
if abs==[]:
    print("Absent: none")
    print("Proxy: ",proxy)
else:
    print("Absent: ",*abs)
    print("Proxy: ",proxy)
    
    