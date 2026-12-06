

n=int(input())
d={}
totfee=0

for i in range(n):
    entry,cnum,time=input().split()
    h,m=time.split(':')
    
    t=(int(h)*60)+int(m)
    
    
    if entry=="IN":
        if cnum not in d:
            d[cnum]=t     
        else:
            print(f"{cnum} ALREADY INSIDE")
    
    elif entry=="OUT":
        if cnum in d:
            tottime=t-d[cnum]
            del d[cnum]
            
            if tottime<=60:
                fee=20
            else:
                e=tottime-60
                th=(e+59)//60
                fee=20+(th*10)
            totfee+=fee
            print(f"{cnum} paid {fee} for {tottime} min")
        else:
            print(f"{cnum} NOT FOUND")
                
print("Still inside: ",len(d))
print("Collected: ",totfee)
