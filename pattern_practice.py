n=4
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1 or i==4 or j==1 or j==4:
            print("*",end="")
        else:
            print(" ",end="")
    print()

print("-"*40)

n=4
for i in range(1,n+1):
    for j in range(1,n+3):
        if i==1 or i==4 or j==1 or j==n+2 :
            print("*",end="")
        else:
            print(" ",end="")
    print()
    
print("-"*40)
n=4
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end="")
    for k in range(1,n+1):
        print("*",end="")
    print()


print("-"*40)

n=4
for i in range(1,n+1):
    for j in range(i):
        print("*",end="")
    print()

print("-"*40)

n=4
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end="")
    for k in range(1,i+i):
        print("*",end="")
    print()

print("-"*40)

n=4
for i in range(1,n+1):
    for j in range(1,n+4):
        if i==4 or i+j==n+1 or j-i==n-1:
            print("*",end="")

        else:
            print(" ",end="")
    print()


print("-"*40)


n=4
for i in range(1,n+1):
    for j in range(i-1):
        print(" ",end="")
    for k in range(n-i+n-i+1):
        print("*",end="")
    print()

print("-"*40)

n=4
for i in range(1,n+1):
    for j in range(1,n+4):
        if i==1 or i-j==n-n or i+j==n+4:
            print("*",end="")
        else:
            print(" ",end="")
    print()

print("-"*40)

n=4
for i in range(1,n+1):
    for j in range(i):
        print("*",end="")
    print()
for i in range(n-1,0,-1):
    for j in range(i):
        print("*",end="")
    print()

print("-"*40)


n=4
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end="")
    for k in range(i):
        print("*",end="")
    print()
n=3
for i in range(1,n+1):
        for j in range(i):
             print(" ",end="")
        for k in range(0,(n-1)*2-i):
             print("*",end="")

        print()
   

print("-"*40)

n=int(input("Enter a number: "))
for i in range(n):
    print((n-i-1)*' '+ (2*i+1) * '*')
for i in range(n-1,0,-1):
     print((n-i)*' '+ (2*i-1) * '*')

num=int(input("enter the number:"))
for i in range(0, num):
    for j in range(0, num-i-1):
        print(" ", end="")
    for j in range(0, i+1):
        print("*",end="")
    print()

for i in range(1, num):
    for i in range(0, i):
        print(" ", end="")
    for j in range(0, num-i-1):
        print("*",end="")
    print()


print("-"*40)

n=4
y=1
for i in range(1,n+1):
   
    for j in range(1,n+1):
        print(y,end="")
    print()

print("-"*40)

n=4
for i in range(1,n+1):
    y=1
    for j in range(1,n+1):
        print(y,end="")
        y+=1
    print()
print("-"*40)
n=4
    
for i in range(1,n+1):
        
        y=i
        
        for j in range(1,n+1):
            print(y,end="")
            
        print()
print("-"*40)

n=4
for i in range(1,n+1):
    y=3
    
    for j in range(1,n):
        if i==1 or i==4 or j==1 or j==n-1 :
            print(y,end="")
            
            
        else:
            
            print(i-1,end="")
          
            
    print()



""""
n=4
y=1

for i in range(1,n+1):
    
    for j in range(i):
        
        
        print(y,end="")
        y+=1
    
    print()

    """""

print("-"*40)


n=4
y=10
for i in range(n,0,-1):
    for j in range(i):
        print(y,end=" ")
        y-=1
    print()


print("-"*40)

n=4
y=7
for i in range(1,n+1):
    y-=1
    
    
    for j in range(n-i+1):
        
        print(y,end="")
        
        
        
        
    print()
    
print("-"*40)

n=4
y=6

for i in range(n):
   
   
   
   
   
   for j in range(n-i):
      
      
      print(y,end="")
      
      
    
   print()
   y-=1
print("-"*40)

n=4
y=3
for i in range(1,n+1):
    for j in range(i):
        print(y,end=" ")
        
    print()
    y+=1


n=4
y=3
for i in range(1,n+1):
   
   for j in range(i):
      
      print(y,end=" ")
      y+=1
      
    
   print()

print("-"*40)


n=4 
y=3
for i in range(1,n+1):
    for j in range(i):
        print(y,end=" ")
        
    print()
    y+=1

print("-"*40)

n=3
y=5
for i in range(n,0,-1):
    for j in range(i):
        print(y,end=" ")
    print()
    y-=1

print("-"*40)

n=5
for i in range(1,n+1):
    for j in range(i):
        print(i,end=" ")
    print()
print("-"*40)

n=5
y=1
for i in range(1,n+1):
    for j in range(i):
        print(y,end=" ")
    print()
    y+=1
print("-"*40)

n=5

for i in range(1,n+1):
    y=1
    
    for j in range(i):
        print(y,end="")
        y+=1
    print()

print("-"*40)

n = 3
y = 1

for i in range(1, n+1):
    for j in range(i):
        print(y, end="")
        y += 1
    print()

print("-"*40)

n=5
y=1
for i in range(n,0,-1):
    for j in range(i):
        print(y,end=" ")
    print()
    y+=1
print("-"*40)

n=5
y=1
for i in range(1,n+1):
    for j in range(n-i+1):
        print(y,end=" ")
    print()
    y+=1
print("-"*40)

n=5
y=5
for i in range(1,n+1):
    for j in range(n-i+1):
        print(y,end=" ")
    print()

print("-"*40)


n=5
y=5
for i in range(n,0,-1):
    for j in range(i):
        print(y,end=" ")
    print()

print("-"*40)


n=5

for i in range(n):
    
    
    for j in range(n-i+1):

        print(j,end=" ")
        
    print()

print("-"*40)

n=5
y=1
for i in range(1,n+1):
    
    for j in range(i):
        print(y,end=" ")
        
    print()
    y+=2
print("-"*40)

n=5
y=5
for i in range(1,n+1):
    for j in range(n-i+1):
        print(y,end=" ")
    print()
    y-=1

print("-"*40)

n=5
for i in range(n,0,-1):
    for j in range(i,0,-1):
        print(j,end="")
    print()
print("-"*40)

n=4
y=1
for i in range(1,n+1):
    
    for j in range(i):
        
        print(y,end=" ")
        y+=1
        
        
    print()



    