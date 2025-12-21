import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("Graphical Solution of Linear Programming Problem")
st.write("Solve LPP using the graphical method (2 variables)")

# PROBLEM TYPE
problem_type = st.selectbox("Select problem type", ["max", "min"])

# OBJECTIVE FUNCTION
st.subheader("Objective Function: Z = c1*x + c2*y")
c1 = st.number_input("Coefficient of x", value=0.0)
c2 = st.number_input("Coefficient of y", value=0.0)
 
# CONSTRAINT INPUT
st.subheader("Constraints (a*x + b*y ≤ c)")
n = st.number_input("Number of constraints", min_value=1, step=1)

constraints = []
for i in range(int(n)):
    st.markdown(f"**Constraint {i+1}**")
    a = st.number_input(f"a (x coefficient)", key=f"a{i}")
    b = st.number_input(f"b (y coefficient)", key=f"b{i}")
    c = st.number_input(f"c (RHS)", key=f"c{i}")
    constraints.append((a, b, c))

x_max_limit = None

for a, b, c in constraints:
    if b == 0 and a != 0:     # x ≤ c/a
        x_bound = c / a
        if x_max_limit is None or x_bound < x_max_limit:
            x_max_limit = x_bound


# SOLVE BUTTON
if st.button("Solve"):

    x_plot = np.linspace(0, 100, 400)
    x_upper = x_max_limit if x_max_limit is not None else 100
    x_fill = np.linspace(0, x_upper, 400)

    y_vals = []

    fig, ax = plt.subplots()

    # Plot constraints
    for a, b, c in constraints:
        if b != 0:
            y_plot = (c - a*x_plot) / b
            ax.plot(x_plot, y_plot, label=f"{a}x + {b}y = {c}")

            y_fill = (c - a*x_fill) / b
            y_vals.append(y_fill)
        else:
            if a != 0:
                ax.axvline(x=c/a, linestyle="--", label=f"x = {c/a}")

    # Feasible region
    if y_vals:
        y_feasible = np.minimum.reduce(y_vals)
        y_feasible[y_feasible < 0] = np.nan
        ax.fill_between(x_fill, y_feasible, alpha=0.4)

    # Corner points
    corner_points = [(0, 0)]

    for i in range(len(constraints)):
        for j in range(i+1, len(constraints)):
            A = np.array([
                [constraints[i][0], constraints[i][1]],
                [constraints[j][0], constraints[j][1]]
            ])
            B = np.array([constraints[i][2], constraints[j][2]])
            try:
                pt = np.linalg.solve(A, B)
                corner_points.append(tuple(pt))
            except:
                pass

    for a, b, c in constraints:
        if b != 0:
            corner_points.append((0, c/b))
        if a != 0:
            corner_points.append((c/a, 0))

    # Feasibility check
    feasible_points = []
    for x_pt, y_pt in corner_points:
        if x_pt >= 0 and y_pt >= 0:
            ok = True
            for a, b, c in constraints:
                if a*x_pt + b*y_pt > c:
                    ok = False
            if ok:
                feasible_points.append((x_pt, y_pt))

    # Objective function evaluation
    Z_values = [c1*x_pt + c2*y_pt for x_pt, y_pt in feasible_points]

    if problem_type == "max":
        optimal_value = max(Z_values)
    else:
        optimal_value = min(Z_values)

    optimal_point = feasible_points[Z_values.index(optimal_value)]

    # Plot optimal point
    ax.scatter(optimal_point[0], optimal_point[1])
    ax.annotate(
        f"Optimal ({optimal_point[0]:.2f}, {optimal_point[1]:.2f})",
        optimal_point,
        textcoords="offset points",
        xytext=(5,5)
    )

    # Graph settings
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Graphical Solution of LPP")
    ax.legend()
    ax.grid(True)

    # Display graph
    st.pyplot(fig)

    # Output
    st.success(
        f"Optimal Solution: x = {optimal_point[0]:.2f}, "
        f"y = {optimal_point[1]:.2f}, "
        f"{'Maximum' if problem_type=='max' else 'Minimum'} Z = {optimal_value:.2f}"
    )
