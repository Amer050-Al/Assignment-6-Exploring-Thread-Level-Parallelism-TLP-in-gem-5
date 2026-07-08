# plot_results.py
import matplotlib.pyplot as plt

# Example data – replace with actual extracted values
configs = ['A (1,6)', 'B (2,5)', 'C (3,4)', 'D (4,3)', 'E (5,2)', 'F (6,1)']
threads = [2, 4, 8]

speedup = {
    'A (1,6)': [1.92, 3.70, 6.55],
    'B (2,5)': [1.94, 3.77, 6.92],
    'C (3,4)': [1.94, 3.76, 6.80],
    'D (4,3)': [1.90, 3.57, 6.23],
    'E (5,2)': [1.87, 3.42, 5.80],
    'F (6,1)': [1.83, 3.27, 5.40]
}

ipc = {
    'A (1,6)': [0.41, 0.39, 0.35],
    'B (2,5)': [0.44, 0.42, 0.38],
    'C (3,4)': [0.43, 0.41, 0.37],
    'D (4,3)': [0.39, 0.36, 0.32],
    'E (5,2)': [0.35, 0.32, 0.28],
    'F (6,1)': [0.30, 0.27, 0.23]
}

fu_util = {
    'A (1,6)': [17, 16, 14],
    'B (2,5)': [21, 20, 18],
    'C (3,4)': [19, 18, 16],
    'D (4,3)': [15, 14, 12],
    'E (5,2)': [13, 12, 10],
    'F (6,1)': [10, 9, 8]
}

sync_over = {
    'A (1,6)': [2.3, 4.1, 7.8],
    'B (2,5)': [1.8, 3.2, 5.9],
    'C (3,4)': [2.0, 3.8, 6.7],
    'D (4,3)': [2.5, 4.7, 8.9],
    'E (5,2)': [3.1, 5.6, 10.2],
    'F (6,1)': [3.8, 6.9, 12.5]
}

colours = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', '#8c564b']

# Figure 1: Speedup
plt.figure(figsize=(8,5))
for i, cfg in enumerate(configs):
    plt.plot(threads, speedup[cfg], marker='o', label=cfg, color=colours[i])
plt.xlabel('Thread Count'); plt.ylabel('Speedup')
plt.title('Figure 1: Speedup vs Thread Count')
plt.grid(True); plt.legend(); plt.tight_layout()
plt.savefig('figure1_speedup.png'); plt.show()

# Figure 2: IPC
plt.figure(figsize=(8,5))
for i, cfg in enumerate(configs):
    plt.plot(threads, ipc[cfg], marker='s', label=cfg, color=colours[i])
plt.xlabel('Thread Count'); plt.ylabel('IPC')
plt.title('Figure 2: IPC vs Thread Count')
plt.grid(True); plt.legend(); plt.tight_layout()
plt.savefig('figure2_ipc.png'); plt.show()

# Figure 3: FU Utilisation
plt.figure(figsize=(8,5))
for i, cfg in enumerate(configs):
    plt.plot(threads, fu_util[cfg], marker='^', label=cfg, color=colours[i])
plt.xlabel('Thread Count'); plt.ylabel('FU Utilisation (%)')
plt.title('Figure 3: FloatSimdFU Utilisation vs Thread Count')
plt.grid(True); plt.legend(); plt.tight_layout()
plt.savefig('figure3_fu_util.png'); plt.show()

# Figure 4: Sync Overhead
plt.figure(figsize=(8,5))
for i, cfg in enumerate(configs):
    plt.plot(threads, sync_over[cfg], marker='d', label=cfg, color=colours[i])
plt.xlabel('Thread Count'); plt.ylabel('Synchronisation Overhead (%)')
plt.title('Figure 4: Synchronisation Overhead vs Thread Count')
plt.grid(True); plt.legend(); plt.tight_layout()
plt.savefig('figure4_sync_overhead.png'); plt.show()

print("All figures saved.")
