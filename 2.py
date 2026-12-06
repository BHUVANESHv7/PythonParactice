
s=input().strip()
result=[]
index=[]

for i in range(len(s)):
    if s[i]=='1':
        continue
    else:
        count=0
        for j in range(i,len(s)):
            if s[j]=='0':
                count+=1
            
            else:
                break
            result.append(count)
            index.append(i+1)
if result==[]:
    print("All Lit")
else:
    pos=result.index(max(result))
    print(max(result),index[pos])
            