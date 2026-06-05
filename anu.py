import matplotlib
import matplotlib.pyplot as plt
def linearsearch(a,key):
    n=len(a)
    for i in range(n):
        if a [i]==key:
            return i
        return -1
a=[13,24,35,46,57]
k=int(input("enter the key element"))
i=linearsearch(a,k)
if i==-1:
    print("key element not found")
else:
    print("key element found at position",i+1)
x=list(range(1,0000))
plt.plot (x,[y for y in x])
plt.title("linear search time complyxity is o(n)")
plt.xlabel("input")
plt.ylabel("time")
plt.show()    
    