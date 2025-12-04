from cpu import TritCPU
from instructions import InstructionSet

cpu = TritCPU()
IS = InstructionSet(cpu)

print("\n=== Trit CPU Demo Execution ===")

# Load trits in 3D grid
IS.execute(["LOAD",0,0,0,2])
IS.execute(["LOAD",1,0,0,1])

# Logic op demo
IS.execute(["AND",0,0,0,1,0,0,(2,0,0)])

# Base‑3 arithmetic demo
A=[2,1,0]
B=[1,2,2]
IS.execute(["ADD3",A,B,None])

print("\n=== 3D Memory Snapshot ===")
for x in range(4):
    for y in range(4):
        print(cpu.grid[x][y])
    print()
