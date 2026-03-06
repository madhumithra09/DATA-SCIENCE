l1=list(map(int,input("list1").split()))
l2=list(map(int,input("list2").split()))
A=''.join(map(str,l1))
a=int(A)
print(a)
b=''.join(map(str,l2))

while a!=0:
    a=a%10
    
    a=a//10
print(a)
