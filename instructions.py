# Instruction set for Trit CPU

class InstructionSet:
    def __init__(self, cpu):
        self.cpu = cpu

    def execute(self, inst):
        op = inst[0]

        if op == "LOAD":
            _,x,y,z,v = inst
            self.cpu.load(x,y,z,v)
            print(f"LOAD {v} → ({x},{y},{z})")

        elif op == "NOT":
            _,x,y,z = inst
            a = self.cpu.read(x,y,z)
            r = self.cpu.t_not(a)
            self.cpu.load(x,y,z,r)
            print(f"NOT: {a} → {r}")

        elif op == "AND":
            _,x1,y1,z1,x2,y2,z2,d = inst
            a = self.cpu.read(x1,y1,z1)
            b = self.cpu.read(x2,y2,z2)
            r = self.cpu.t_and(a,b)
            self.cpu.load(*d, r)
            print(f"AND: {a} & {b} → {r}")

        elif op == "ADD3":
            _,A,B,OUT = inst
            res,carry = self.cpu.add3(A,B)
            print(f"ADD3:
 A={A}
 B={B}
 SUM={res} CARRY={carry}")
