"""
While loop can execute statements as long as the condition is true."""

i=0
while i<6:
    print(i)
    i+=1 #if we do not increment here the loop will run infinite.

print("i is no longer less than 6")

#Break statement.
# we can stop the while loop even if the condition is true.

x=0
while x<5:
    print(x)
    x+=1
    if x==3:
        break


#continue statement.
#we can stop the current iteration and we move to the next one.

a=1
while a<6:
    a+=1
    if a==4:
        continue
    print(a)
