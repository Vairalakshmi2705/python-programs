import array
n=int(input("Enter size of array:"))
a=array.array('i')
for i in range(n):
    val=int(input())
    a.append(val)  
print("Your array: ",a)  
for i in range(n):
    for j in range(i+1,n):
        min=i 
        if a[j]<a[min]:
            min=j
        a[i],a[min]=a[min],a[i]
print("Sorted array:",a)            