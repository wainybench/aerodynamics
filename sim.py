import matplotlib.pyplot as plt
import numpy as np

k = 0.001# motor/prop constant
pitch = 5# inches
D = np.linspace(4, 12, 50)  # inches
current = k * (D**4) / (pitch**2)
plt.figure()
plt.plot(D, current)
plt.xlabel("Propeller Diameter (inches)")
plt.ylabel("Current Draw (arbitrary units)")
plt.title("Simulation: Effect of Propeller Diameter on Current Draw")
plt.grid(True)
plt.show()
