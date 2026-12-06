

l=input().upper().split()
menu = {
    'T': ('Tea', 10),'C': ('Coffee', 15),'S': ('Samosa', 12),
    'V': ('Vada', 8),'P': ('Puff', 20)
}
s=[]
for i in l:
    if i not in s:
        s.append(i)
        
invalid=0

for i in s:
    if i in menu:
        count=l.count(i)
        print(f"{menu[i][0]} x {menu[i][1]} = {menu[i][1]*count}")
        sum=menu[i][0]*count
    else:
        invalid+=1
        
print("Invalid Codes: ",invalid)
print("Total: ",sum)