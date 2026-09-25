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

M_values = [2, 5, 10, 20]
N_values = [11, 15, 18, 20]

data = np.array([
    [6.31, 6.33, 6.37, 6.39],
    [6.3, 6.31, 6.36, 6.37],
    [6.29, 6.29, 6.32, 6.32],
    [6.29, 6.3, 6.3, 6.32]
])

plt.figure(figsize=(8, 6))
ax = sns.heatmap(data,
            xticklabels=N_values,
            yticklabels=M_values,
            cmap='Greens_r',
            annot=True,
            fmt='.2f',
            annot_kws={'size': 24, 'weight': 'bold'},
            cbar_kws={'label': 'Metric (%)'})
plt.xlabel('N')
plt.ylabel('M')
plt.xlabel('N', fontsize=20)
plt.ylabel('M', fontsize=20)
plt.xticks(fontsize=20)
plt.yticks(fontsize=20)
ax.collections[0].colorbar.ax.tick_params(labelsize=20)
ax.collections[0].colorbar.set_label('Metric (%)', size=20)
plt.title('TTG Heatmap', fontsize=20)
plt.tight_layout()
if len(sys.argv) > 1 and "pgf" == sys.argv[1]:
    plt.savefig('casc_ttg_heatmap.pgf', bbox_inches='tight')
else:
    plt.show()
