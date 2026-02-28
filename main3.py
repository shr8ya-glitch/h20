class pairs:
    def two(self,n,t):
        l={}
        for i,n in enumerate(n):
            if t-n in l:
                return [l[t-n],i]
            l[n]=i
v=int(input("Enter sum to search:"))
print(pairs().two((10,20,30,40,50),v))