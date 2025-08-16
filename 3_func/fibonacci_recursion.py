#pibonacci

def pibo(n):
    if n <= 1:
        return n
    else:
       return (pibo(n-1) + pibo(n-2))

n = int(input("몇 번째 피보나치수를 원하세요"))
if n<=0:
    print("error")
else :
    print(pibo(n))
