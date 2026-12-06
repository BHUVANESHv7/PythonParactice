
n=int(input())

for i in range(n):
    m=int(input())
    if m==999999:
        res="000000"
        print(res,1)
    else:
        for i in range(m+1,1000000):
            temp=i
            rev=0
            for _ in range(6):
                dig=temp%10
                rev=rev*10+dig
                temp//=10
            if rev==i:
                print(f"{rev:06d}",rev-m)
                break
                        