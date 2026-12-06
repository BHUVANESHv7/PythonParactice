n,m=map(int,input().split("/"))
week=["Thursday","Friday","Saturday","Sunday","Monday","Tuesday","Wednesday"]
month=[31,28,31,30,31,30,31,31,30,31,30,31]

if 1<=m<=12 and 1<=n<=month[m-1]:
    tot=0
    for j in range(m):
        tot+=month[j]
        o=j
    tot-=month[o]-n
    
    if week[(tot%7)-1] not in ["Saturday","Sunday"]:
        print(week[(tot%7)-1],"Day",tot,"Working")
    else:
        print(week[(tot%7)-1],"Day",tot,"Holiday")
        
else:
    print("Invalid Date")
