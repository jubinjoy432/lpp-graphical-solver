import numpy as np
import matplotlib.pyplot as plt

# PROBLEM TYPE
problem_type = input("Enter problem type (max/min): ").strip().lower()

# OBJECTIVE FUNCTION
print("Objective Function: Z = c1*x + c2*y")
c1 = float(input("Enter coefficient of x: "))
c2 = float(input("Enter coefficient of y: "))


# CONSTRAINTS
n = int(input("\nEnter number of constraints: "))
constraints = []

for i in range(n):
    print(f"\nConstraint {i+1} (a*x + b*y ≤ c)")
    a = float(input("Enter coefficient of x: "))
    b = float(input("Enter coefficient of y: "))
    c = float(input("Enter RHS value: "))
    constraints.append((a, b, c))

# PLOTTING
x = np.linspace(0, 10, 400)
y_vals = []

plt.figure()

for a, b, c in constraints:
    y = (c - a*x) / b
    plt.plot(x, y, label=f"{a}x + {b}y = {c}")
    y_vals.append(y)

# FEASIBLE REGION
y_feasible = np.minimum.reduce(y_vals)
y_feasible[y_feasible < 0] = np.nan
plt.fill_between(x, y_feasible, alpha=0.4)

# CORNER POINTS
corner_points = [(0, 0)]

for i in range(len(constraints)):
    for j in range(i+1, len(constraints)):
        A = np.array([
            [constraints[i][0], constraints[i][1]],
            [constraints[j][0], constraints[j][1]]
        ])
        B = np.array([constraints[i][2], constraints[j][2]])
        try:
            point = np.linalg.solve(A, B)
            corner_points.append(tuple(point))
        except:
            pass

for a, b, c in constraints:
    if b != 0:
        corner_points.append((0, c/b))
    if a != 0:
        corner_points.append((c/a, 0))

# FEASIBILITY CHECK
feasible_points = []

for x_pt, y_pt in corner_points:
    if x_pt >= 0 and y_pt >= 0:
        ok = True
        for a, b, c in constraints:
            if a*x_pt + b*y_pt > c:
                ok = False
        if ok:
            feasible_points.append((x_pt, y_pt))

# OBJECTIVE FUNCTION VALUES
Z_values = [c1*x_pt + c2*y_pt for x_pt, y_pt in feasible_points]

# OPTIMAL SOLUTION
if problem_type == "max":
    optimal_value = max(Z_values)
elif problem_type == "min":
    optimal_value = min(Z_values)
else:
    print("Invalid problem type")
    exit()

optimal_point = feasible_points[Z_values.index(optimal_value)]

# PLOT OPTIMAL POINT
plt.scatter(optimal_point[0], optimal_point[1])
plt.annotate(
    f"Optimal ({optimal_point[0]:.2f}, {optimal_point[1]:.2f})",
    optimal_point,
    textcoords="offset points",
    xytext=(5,5)
)

plt.xlim(0, 10)
plt.ylim(0, 10)
plt.xlabel("x")
plt.ylabel("y")
plt.title("Graphical Solution of LPP")
plt.legend()
plt.grid(True)
plt.show()

# OUTPUT
print("\nOptimal Solution:")
print("x =", round(optimal_point[0], 2))
print("y =", round(optimal_point[1], 2))

if problem_type == "max":
    print("Maximum Z =", round(optimal_value, 2))
else:
    print("Minimum Z =", round(optimal_value, 2))
