mark=[67,93,98,45,68]
sum=0
for i in mark:
    sum=sum+i
print("Total marks=",sum)
print("average=",sum/len(mark))
print(max(mark))
print(min(mark))
mark.sort()
print(mark)
print(mark[::-1])
