
s=input().upper().strip()
u=""
for i in range(len(s)):
   if s[i] not in u:
       u+=s[i]
res=""
index=0
minl=len(s)+1

i=0
while i<len(s):
    j=i+1
    while j<len(s):
        ss=s[i:j+1]
        
        if all(ch in ss for ch in u):
            if len(ss)<minl:
                minl=len(ss)
                index=i+1
                res=ss
            break
        j+=1
    i+=1                
print(len(res),index)
print(res)            
            