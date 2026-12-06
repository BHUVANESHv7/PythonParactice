n=int(input())
l=list(map(int,input().split()))
s=sum(l)

if s%n!=0:
    print(-1)
else:
    d=s//n
    move=0
    step=0
    for i in l:
        step+=i-d
        if step<0:
            move-=step
        else:
            move+=step
    print(move)
    