import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import mpmath

# 1. Setup the complex grid
# sigma (Real part) ranges from -0.5 to 1.5
# t (Imaginary part) ranges from 10 to 30 to capture the first three zeros
sigma_vals = np.linspace(-0.5, 1.5, 150)
t_vals = np.linspace(10, 28, 300)
X, Y = np.meshgrid(sigma_vals, t_vals)

# 2. Evaluate the Riemann Zeta function |zeta(sigma + it)|
print("Calculating Riemann Zeta landscape. This may take a moment...")
Z = np.zeros_like(X)
for i in range(X.shape[0]):
    for j in range(X.shape[1]):
        # mpmath requires standard python complex/float types
        c = complex(X[i, j], Y[i, j])
        # FIXED: Use Python's built-in abs() to get the magnitude of the mpmath complex object
        Z[i, j] = float(abs(mpmath.zeta(c)))

# Clip the Z values to prevent massive peaks from flattening the visual troughs
Z = np.clip(Z, 0, 4)

# 3. Create Custom Color Mapping for T-SVT Phase Transition
# Blue for sigma < 0.5 (Frozen Superfluid)
# Red/Orange for sigma > 0.5 (Melted Normal Fluid)
colors = np.zeros(X.shape + (4,)) # RGBA array
for i in range(X.shape[0]):
    for j in range(X.shape[1]):
        val = Z[i, j] / 4.0  # Normalize Z for shading
        if X[i, j] < 0.5:
            # Deep blue to icy blue
            colors[i, j] = [0.1, 0.4 + 0.3*val, 0.8 + 0.2*val, 0.9]
        else:
            # Deep red to fiery orange (turbulent melt)
            colors[i, j] = [0.9 - 0.2*val, 0.2 + 0.4*val, 0.1, 0.9]

# 4. Initialize the 3D Plot
fig = plt.figure(figsize=(14, 10))
ax = fig.add_subplot(111, projection='3d')
ax.set_facecolor('#0b132b') # Dark background to match your site aesthetics
fig.patch.set_facecolor('#0b132b')

# 5. Plot the Zeta Surface
surf = ax.plot_surface(X, Y, Z, facecolors=colors, rstride=1, cstride=1, 
                       linewidth=0, antialiased=True, shade=True)

# 6. Plot the Critical Line (Event Horizon / Melt Line)
# This is a solid glowing line strictly at sigma = 0.5
t_line = np.linspace(10, 28, 100)
x_line = np.full_like(t_line, 0.5)
# FIXED: Use built-in abs() here as well
z_line = [float(abs(mpmath.zeta(complex(0.5, t)))) for t in t_line]
ax.plot(x_line, t_line, z_line, color='#6fffe9', linewidth=3, label='Phase Boundary (\u03c3 = 1/2)', zorder=5)

# 7. Plot the Zeros (Acoustic Vortex Rings)
# The first three non-trivial zeros of the Riemann Zeta function
zeros_t = [14.1347, 21.0220, 25.0108]

for t_z in zeros_t:
    # Create parametric rings sitting in the troughs (z=0)
    theta = np.linspace(0, 2*np.pi, 50)
    ring_x = 0.5 + 0.08 * np.cos(theta) # Ring radius in sigma
    ring_y = t_z + 0.4 * np.sin(theta)  # Ring radius in t
    ring_z = np.zeros_like(theta)       # Sitting at the absolute bottom
    
    ax.plot(ring_x, ring_y, ring_z, color='#f1c40f', linewidth=2.5, zorder=10)
    # Scatter point for the absolute center
    ax.scatter([0.5], [t_z], [0], color='#ffffff', s=30, zorder=11)

# 8. Aesthetics and Labels
ax.set_xlabel('Real Part (\u03c3)', color='white', fontsize=12, labelpad=10)
ax.set_ylabel('Imaginary Part (t)', color='white', fontsize=12, labelpad=10)
ax.set_zlabel('Magnitude |\u03b6(\u03c3 + it)|', color='white', fontsize=12, labelpad=10)
ax.set_title('T-SVT: Thermodynamic Equilibrium of Acoustic Harmonics\nThe Riemann Zeta Phase Boundary', color='white', fontsize=16, pad=20)

# Change axis tick colors to white
ax.tick_params(axis='x', colors='white')
ax.tick_params(axis='y', colors='white')
ax.tick_params(axis='z', colors='white')

# Make panes transparent to focus on the surface
ax.xaxis.pane.fill = False
ax.yaxis.pane.fill = False
ax.zaxis.pane.fill = False

# Set viewing angle
ax.view_init(elev=35, azim=-125)
ax.legend(loc='upper right', facecolor='#1c2541', edgecolor='#d4af37', labelcolor='white')

# Save and Show
plt.tight_layout()
plt.savefig('tsvt_riemann_phase_diagram.png', dpi=300, bbox_inches='tight', facecolor=fig.get_facecolor())
print("Plot saved as 'tsvt_riemann_phase_diagram.png'. Opening interactive window...")
plt.show()