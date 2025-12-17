import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 400)
y1 = 4 - x
y2 = (6 - x) / 3
plt.plot(x, y1, label="x + y = 4")
plt.plot(x, y2, label="x + 3y = 6")
y_feasible = np.minimum(y1, y2)
y_feasible[y_feasible < 0] = np.nan

plt.fill_between(x, y_feasible, alpha=0.4)
plt.xlim(0, 10)
plt.ylim(0, 10)

plt.xlabel("x")g
plt.ylabel("y")
plt.title("Graphical Solution of LPP")
plt.legend()
plt.grid(True)
plt.show()
