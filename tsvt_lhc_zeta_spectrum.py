import numpy as np
import matplotlib.pyplot as plt

# 1. Theoretical Data: The first 10 non-trivial Riemann Zeta zeros (Imaginary parts)
zeta_zeros = [14.1347, 21.0220, 25.0108, 30.4249, 32.9351, 
              37.5862, 40.9187, 43.3271, 48.0052, 49.7738]

# 2. Generate the Simulated LHC Acoustic Decay Spectrum (Fourier Transform)
# Create the x-axis: Normalized Energy / Acoustic Frequency
x = np.linspace(10, 55, 2500)

# Create a baseline "detector noise" floor
np.random.seed(42)  # Fixed seed so the noise looks identical every time you render
noise = np.random.normal(0, 0.08, len(x)) 
background_curve = 1.5 * np.exp(-0.05 * (x - 10))  # General decay of background energy
noise_floor = background_curve + noise + 0.2

# Build the resonant acoustic peaks (Lorentzian profiles simulating fluid resonance)
signal = np.zeros_like(x)
for i, z in enumerate(zeta_zeros):
    # Higher harmonics have slightly less energy and broader linewidths (viscous damping)
    amplitude = 2.5 / (1 + 0.15 * i) 
    linewidth = 0.35 + 0.05 * i      
    
    # Lorentzian peak formula
    signal += amplitude * (linewidth**2 / ((x - z)**2 + linewidth**2))

# Combine the pristine signal with the chaotic detector noise
lhc_data = signal + noise_floor

# 3. Initialize the Plot with T-SVT Aesthetic
fig, ax = plt.subplots(figsize=(12, 6))
fig.patch.set_facecolor('#0b132b')
ax.set_facecolor('#0b132b')

# 4. Plot the Simulated LHC Data
ax.plot(x, lhc_data, color='#4facfe', linewidth=1.5, label='LHC Acoustic Decay Spectrum (Simulated)')
ax.fill_between(x, lhc_data, 0, color='#4facfe', alpha=0.2)

# 5. Plot the Theoretical Zeta Zeros (The Primon Gas Overtones)
for i, z in enumerate(zeta_zeros):
    # Only label the first one to avoid cluttering the legend
    label = 'Zeta Zeros ($\sigma = 1/2$)' if i == 0 else ""
    ax.axvline(x=z, color='#f1c40f', linestyle='--', linewidth=1.5, alpha=0.8, label=label)
    
    # Add small text labels above the peaks
    ax.text(z, 2.8 - (i * 0.1), f'$\\zeta_{{{i+1}}}$', color='#f1c40f', 
            ha='center', va='bottom', fontsize=10, fontweight='bold')

# 6. Formatting and Aesthetics
ax.set_xlim(10, 55)
ax.set_ylim(0, 3.2)

ax.set_xlabel('Normalized Acoustic Frequency / Decay Energy ($E / E_0$)', color='white', fontsize=12, labelpad=10)
ax.set_ylabel('Power Spectral Density (Arbitrary Units)', color='white', fontsize=12, labelpad=10)
ax.set_title('T-SVT: Vacuum Melt Harmonic Decay\nAlignment of LHC Spectrum with Riemann Zeta Zeros', color='white', fontsize=16, pad=15)

# Axis colors
ax.tick_params(axis='x', colors='white')
ax.tick_params(axis='y', colors='white')
ax.spines['bottom'].set_color('white')
ax.spines['left'].set_color('white')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

# Grid and Legend
ax.grid(True, color='white', alpha=0.05, linestyle='-')
legend = ax.legend(loc='upper right', facecolor='#1c2541', edgecolor='#d4af37', labelcolor='white', fontsize=11)
legend.get_frame().set_alpha(0.9)

# Save and Show
plt.tight_layout()
plt.savefig('tsvt_lhc_zeta_spectrum.png', dpi=300, bbox_inches='tight', facecolor=fig.get_facecolor())
print("Plot saved as 'tsvt_lhc_zeta_spectrum.png'. Opening window...")
plt.show()