n=4
print("=== Counting Game points (n=",n,"rounds)=== ")
print()

total=n*(n+1)//2
print("Formula way: total=",total,"| steps=1")

total=0
steps=0
for round_num in range(1,n+1):
    total+= round_num
    steps+= 1
print("loop way    :total=",total,"| steps=",steps)

total=0
steps=0
for round_num in range(1,n+1):
    for point in range(1,round_num+1):
        total+=1
        steps+=1
print("Nested loop: total=",total,"|steps=",steps)

n=10
print("=== Counting Game points (n=",n,"rounds)=== ")
print()

total=n*(n+1)//2
print("Formula way: total=",total,"| steps=1")

total=0
steps=0
for round_num in range(1,n+1):
    total+= round_num
    steps+= 1
print("loop way    :total=",total,"| steps=",steps)

total=0
steps=0
for round_num in range(1,n+1):
    for point in range(1,round_num+1):
        total+=1
        steps+=1
print("Nested loop: total=",total,"|steps=",steps)



