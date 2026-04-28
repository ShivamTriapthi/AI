class POP:
    def __init__(self, st, g):
        self.s = st
        self.g = g
        self.p = []

    def clear(self, b):
        for c in self.s[:]:
            if c.startswith("On(") and c.endswith("," + b + ")"):
                x = c.split("(")[1].split(",")[0]

                # Unstack
                self.p.append(f"Unstack({x},{b})")
                self.s.remove(c)
                self.s.append(f"Holding({x})")
                self.s.append(f"Clear({b})")

                # PutDown
                self.p.append(f"PutDown({x})")
                self.s.remove(f"Holding({x})")
                self.s.append(f"OnTable({x})")
                self.s.append("ArmEmpty")

    def achieve(self, g):
        if g in self.s:
            return

        if g.startswith("On("):
            x, y = g[3:-1].split(",")

            # Clear y if needed
            if f"Clear({y})" not in self.s:
                self.clear(y)

            # Clear x if needed
            if f"Clear({x})" not in self.s:
                self.clear(x)

            # Make arm empty
            if "ArmEmpty" not in self.s:
                for c in self.s[:]:
                    if c.startswith("Holding("):
                        b = c[8:-1]
                        self.p.append(f"PutDown({b})")
                        self.s.remove(c)
                        self.s.append(f"OnTable({b})")
                        self.s.append("ArmEmpty")

            # Pick or Unstack x
            if f"OnTable({x})" in self.s:
                self.p.append(f"PickUp({x})")
                self.s.remove(f"OnTable({x})")
                self.s.remove("ArmEmpty")
                self.s.append(f"Holding({x})")
            else:
                for c in self.s[:]:
                    if c.startswith(f"On({x},"):
                        z = c.split(",")[1][:-1]
                        self.p.append(f"Unstack({x},{z})")
                        self.s.remove(c)
                        self.s.append(f"Holding({x})")
                        self.s.append(f"Clear({z})")

            # Stack x on y
            self.p.append(f"Stack({x},{y})")
            self.s.remove(f"Holding({x})")
            self.s.append(g)
            self.s.append("ArmEmpty")

    def solve(self):
        print("\nInitial:", self.s)
        print("Goal:", self.g)

        for g in self.g:
            self.achieve(g)

        print("\nPlan:")
        for step in self.p:
            print(step)


# Input
init = [input("Init: ") for _ in range(int(input("n init: ")))]
goal = [input("Goal: ") for _ in range(int(input("n goal: ")))]

# Run
POP(init, goal).solve()