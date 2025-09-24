list=[]
n=int(input("enter the limit")) 
for i in range(n):
    a=int(input("entre the first value"))
    b=int(input("enter the second value"))
    list.append((a,b))
for i in range(n+1):
 for j in range (n-1):
    if (list [j][1]>list [j-1][1]):
         list [j],list[j+1]=list[j+1],list[j]
print(list)
