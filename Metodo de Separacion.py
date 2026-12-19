import numpy as np
import matplotlib.pyplot as plt

# Parametros
k = 1.0
y0 = 10.0
h = 0.2
t_values = np.arange(0.0, 1.0 + h / 2, h)

# Euler
y_euler = np.zeros_like(t_values)
y_euler[0] = y0
for i in range(len(t_values) - 1):
    dydt = -k * y_euler[i]
    y_euler[i + 1] = y_euler[i] + h * dydt

# Solucion analitica
t_fine = np.linspace(0.0, 1.0, 200)
y_exact_fine = y0 * np.exp(-k * t_fine)
y_exact_pts = y0 * np.exp(-k * t_values)

# Tabla comparativa
print(f"{'t':>4} | {'Euler':>10} | {'Analitica':>10} | {'Error abs':>10}")
print("-" * 44)
for t, ye, ya in zip(t_values, y_euler, y_exact_pts):
    print(f"{t:4.1f} | {ye:10.6f} | {ya:10.6f} | {abs(ya - ye):10.6f}")

# Grafica
plt.plot(t_fine, y_exact_fine, label="Solucion analitica: 10e^(-t)")
plt.plot(t_values, y_euler, "o--", label="Euler (h = 0.2)")
plt.xlabel("t")
plt.ylabel("y(t)")
plt.title("Comparacion: Solución analítica vs. Metodo de Euler")
plt.legend()
plt.grid(True)
plt.show()