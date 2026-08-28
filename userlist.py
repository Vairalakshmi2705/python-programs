n=int(input("enter size of the list"))
a=[]
for i in range(n):
    i=int(input())
    a.append(i)
large[0] #1
for i in a:
    if i>large:
        large=i 
print(large)
        
    
    