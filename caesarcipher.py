m=input("Enter a msg:")
n=int(input("Enter a no:"))
s=" "
for i in m:
    c=ord(i)  
    s=s+chr(c+n)  
print("Secret CODE:",s)
print("Program over...")    