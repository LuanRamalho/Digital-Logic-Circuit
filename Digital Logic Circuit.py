import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon, Circle

fig, ax = plt.subplots(figsize=(10, 3))

# --- 1. PORTA AND (AZUL) ---
# Entradas do AND
ax.plot([0.0, 0.75], [0.35, 0.35], color='blue', lw=3.5)
ax.plot([0.0, 0.75], [-0.35, -0.35], color='blue', lw=3.5)

# Corpo reto da porta AND
ax.plot([0.75, 0.75], [-0.65, 0.65], color='blue', lw=3.5)
ax.plot([0.75, 1.35], [0.65, 0.65], color='blue', lw=3.5)
ax.plot([0.75, 1.35], [-0.65, -0.65], color='blue', lw=3.5)

# Semicírculo frontal do AND
t_and = np.linspace(-np.pi/2, np.pi/2, 100)
ax.plot(1.35 + 0.65 * np.cos(t_and), 0.65 * np.sin(t_and), color='blue', lw=3.5)

# Saída do AND
ax.plot([2.0, 2.5], [0.0, 0.0], color='blue', lw=3.5)


# --- 2. PORTA OR (VERDE) ---
# Duas barras horizontais verdes de entrada
ax.plot([2.45, 3.27], [0.35, 0.35], color='green', lw=3.5)
ax.plot([2.45, 3.27], [-0.35, -0.35], color='green', lw=3.5)

t = np.linspace(0, 1, 100)

# Arco côncavo traseiro (crescente)
x_back = (1 - t)**2 * 3.15 + 2 * (1 - t) * t * 3.50 + t**2 * 3.15
y_back = (1 - t)**2 * 0.65 + 2 * (1 - t) * t * 0.0 + t**2 * (-0.65)
ax.plot(x_back, y_back, color='green', lw=3.5)

# Curva superior do OR
x_top = (1 - t)**2 * 3.15 + 2 * (1 - t) * t * 3.85 + t**2 * 4.50
y_top = (1 - t)**2 * 0.65 + 2 * (1 - t) * t * 0.70 + t**2 * 0.0
ax.plot(x_top, y_top, color='green', lw=3.5)

# Curva inferior do OR
x_bot = (1 - t)**2 * 3.15 + 2 * (1 - t) * t * 3.85 + t**2 * 4.50
y_bot = (1 - t)**2 * (-0.65) + 2 * (1 - t) * t * (-0.70) + t**2 * 0.0
ax.plot(x_bot, y_bot, color='green', lw=3.5)

# Saída do OR
ax.plot([4.5, 5.2], [0.0, 0.0], color='green', lw=3.5)


# --- 3. PORTA NOT (VERMELHA) ---
# Entrada do NOT
ax.plot([5.2, 6.4], [0.0, 0.0], color='red', lw=3.5)

# Triângulo do NOT
triangulo = Polygon([[6.4, 0.65], [6.4, -0.65], [7.4, 0.0]], closed=True, edgecolor='red', facecolor='none', lw=3.5)
ax.add_patch(triangulo)

# Círculo de inversão do NOT
circulo_not = Circle((7.55, 0.0), 0.15, edgecolor='red', facecolor='none', lw=3.5)
ax.add_patch(circulo_not)

# Saída final
ax.plot([7.7, 8.8], [0.0, 0.0], color='red', lw=3.5)


# --- AJUSTES DA TELA ---
ax.set_xlim(-0.2, 9.0)
ax.set_ylim(-1.0, 1.0)
ax.set_aspect('equal')
ax.axis('off')

plt.tight_layout()
plt.show()
