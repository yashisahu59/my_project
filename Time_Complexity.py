for i in range(4):
    for i in range(3):
        print("Hello")
        #time complexity O(1)
        
        
for i in range(1,4):
    for j in range(1,3):
        print(i,j)#time complexity O(1)
        
for i in range(1,4):
    for j in range(1,3):
        print(i,j)#ol-3,il-2,total-6,tc-O(1)
        n = 5
        for i in range(n):
            for j in range (5):
                print("DSA")#ol-n,il-5,total-5n,tc-O(n)
                

n = 10
for i in range(n):
    for j in range(n):
        print("Hello")#ol -n,il- n,total - n^2,tc-O(n^2)
        

n = 5
for i in range(n):
    for j in range(5):
        for k in range(n):
            print("DSA")#ol-n,il-5,sil-n,total-n*5*n = 5n^2,tc-O(n^2)
            
n = 7
for i  in range(n):
    print("A")
for j in range(n):
    print("B")
for k in range(n):
    print("C")#tp - 3n , tc - O(n^2)ss