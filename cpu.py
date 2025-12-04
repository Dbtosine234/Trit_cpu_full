# Trit CPU with 3D Processing

class TritCPU:
    def __init__(self):
        self.size = 4
        self.grid = [[[0]*4 for _ in range(4)] for _ in range(4)]

    # === Basic memory ops ===
    def load(self, x,y,z,v):
        self.grid[x][y][z] = v

    def read(self, x,y,z):
        return self.grid[x][y][z]

    # === Unary/Binary Trit Logic ===
    def t_not(self,a): return 2-a
    def t_and(self,a,b): return min(a,b)
    def t_or(self,a,b): return max(a,b)
    def t_xor(self,a,b): return (a+b)%3
    def t_nand(self,a,b): return self.t_not(self.t_and(a,b))
    def t_nor(self,a,b): return self.t_not(self.t_or(a,b))

    # Majority of three trits
    def t_maj(self,a,b,c):
        return sorted([a,b,c])[1]

    # Comparator: returns 2 if a>b, 1 if equal, 0 if a<b
    def t_compare(self,a,b):
        if a>b: return 2
        if a==b: return 1
        return 0

    # === Base‑3 arithmetic ===
    def add3(self, A, B):
        res=[]; carry=0
        for i in range(len(A)):
            s=A[i]+B[i]+carry
            res.append(s%3)
            carry=s//3
        return res, carry

    def sub3(self, A, B):
        res=[]; borrow=0
        for i in range(len(A)):
            d=A[i]-B[i]-borrow
            if d<0:
                d+=3
                borrow=1
            else:
                borrow=0
            res.append(d)
        return res, borrow

