import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

num_g = [1]
den_g = [1, 3, 2]

kp1 = 2.0   
kp2 = -1.95 
kp3 = -2.5   

w = np.linspace(0, 5, 1000)
X = (2 + kp1) - w**2  
Y = 3 * w             

t = np.linspace(0, 15, 2000)

num_z1 = [kp1]
den_z1 = [1, 3, 2 + kp1]
sys1 = signal.TransferFunction(num_z1, den_z1)
_, y1 = signal.step(sys1, T=t)

num_z2 = [kp2]
den_z2 = [1, 3, 2 + kp2]
sys2 = signal.TransferFunction(num_z2, den_z2)
_, y2 = signal.step(sys2, T=t)

num_z3 = [kp3]
den_z3 = [1, 3, 2 + kp3]
sys3 = signal.TransferFunction(num_z3, den_z3)
_, y3 = signal.step(sys3, T=t)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 12))

ax1.plot(X, Y, 'b-', lw=2, label=f'M(jω) dla kp = {kp1}')
ax1.axhline(0, color='k', lw=0.8)
ax1.axvline(0, color='k', lw=0.8)
ax1.plot(X[0], Y[0], 'ro', label='ω = 0') 
ax1.set_title('Charakterystyka Michajłowa układu zamkniętego')
ax1.set_xlabel('Re[M(jω)]')
ax1.set_ylabel('Im[M(jω)]')
ax1.grid(True, ls='--', alpha=0.6)
ax1.legend()

ax2.plot(t, y1, 'g-', lw=2, label=f'kp1 = {kp1} (Stabilny)')
ax2.plot(t, y2, 'y--', lw=2, label=f'kp2 = {kp2} (Blisko granicy)')
ax2.plot(t, y3, 'r-', lw=2, label=f'kp3 = {kp3} (Niestabilny)')
ax2.set_title('Odpowiedź skokowa układu zamkniętego dla różnych wzmocnień regulatora P')
ax2.set_xlabel('Czas [s]')
ax2.set_ylabel('Amplituda wyjściowa y(t)')
ax2.grid(True, ls='--', alpha=0.6)
ax2.legend()

ax2.set_ylim([-5, 5]) 

plt.tight_layout(h_pad=2.0)
plt.show()
