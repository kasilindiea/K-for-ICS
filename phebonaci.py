'''
i =1
j = 1
n=0
k=0
print(i,"\n",j)
while n <= 10:
    n +=1
    k =i+j
    i = j
    j = k
    print(k)
'''

'''
def phbo(n):
    if n>=0:
        y = phbo(n-1)
        x = phbo(n-2)
        if n == 0:
            return 0
        if n==1:
            return 1
        if n==2:
            return 1
        return x+y

t = phbo(10)
print(t)
if not phbo(-1):
    print("yes")
'''