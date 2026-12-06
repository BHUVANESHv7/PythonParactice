
a,b=map(int,input().split("/"))

week=["Thursday","Friday","Saturday","Sunday","Monday","Tuesday","Wednesday"]

month=[31,28,31,30,31,30,31,31,30,31,30,31]

tot=0
k=0
for j in range(b):
    tot+=month[j]
    k=j
tot-=month[j]-a
if a<=month[b-1] and b<=12:
    if week[tot%7-1] not in ["Saturday","Sunday"]:
        print(week[tot%7-1],"Day",tot,"Working")
    else:
        print(week[tot%7-1],"Day",tot,"Holiday")
else:
    print("Invalid Date")
