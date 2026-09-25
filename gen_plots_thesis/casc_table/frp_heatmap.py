import sys
import matplotlib
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np


font = {'family': 'normal', 'size': 15}

if len(sys.argv) > 1 and "pgf" == sys.argv[1]:
    matplotlib.use("pgf")
    matplotlib.rcParams.update({
        "pgf.texsystem": "pdflatex",
        'font.family': 'serif',
        'text.usetex': True,
        'pgf.rcfonts': False,
        'pgf.preamble': r'\usepackage{amsmath}\usepackage{amssymb}',
    })
    
M_values = [100]
N_values = [20, 40, 60, 80, 100]

data = np.array([
    [46, 75, 96, 96, 96],
])

# fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8, 2))
plt.figure(figsize=(8, 1.8))
ax = sns.heatmap(data,
            xticklabels=N_values,
            yticklabels=M_values,
            cmap='Greens',
            annot=True,
            fmt='.1f',
            annot_kws={'size': 24, 'weight': 'bold'},
            cbar_kws={'label': 'Metric (%)'})

# ax = sns.heatmap(np.array([[96]]),
#             xticklabels=[100],
#             yticklabels=[100],
#             cmap='Greens',
#             annot=True,
#             fmt='.1f',
#             annot_kws={'size': 24, 'weight': 'bold'},
#             cbar_kws={'label': 'Metric (%)'})

plt.xlabel('N')
plt.ylabel('M')
plt.xlabel('N', fontsize=20)
plt.ylabel('M', fontsize=20)
plt.xticks(fontsize=20)
plt.yticks(fontsize=20)
ax.collections[0].colorbar.ax.tick_params(labelsize=20)
ax.collections[0].colorbar.set_label('Metric (%)', size=20)
plt.title('Solution Rate Heatmap', fontsize=20)
plt.tight_layout()
if len(sys.argv) > 1 and "pgf" == sys.argv[1]:
    plt.savefig('casc_sol_heatmap.pgf', bbox_inches='tight')
else:
    plt.show()
