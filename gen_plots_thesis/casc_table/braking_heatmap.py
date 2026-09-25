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
    [35.3, 39.1, 45.2, 46.1],
    [24.2, 30.7, 36.0, 46.5],
    [13.8, 24.1, 28.6, 40.2],
    [24.8, 42.0, 55.3, 79.5]
])

plt.figure(figsize=(8, 6))
ax = sns.heatmap(data,
            xticklabels=N_values,
            yticklabels=M_values,
            cmap='Reds',
            annot=True,
            annot_kws={'size': 24, 'weight': 'bold'},
            fmt='.1f',
            cbar_kws={'label': 'Metric (%)'})
plt.xlabel('N')
plt.ylabel('M')
plt.xlabel('N', fontsize=20)
plt.ylabel('M', fontsize=20)
plt.xticks(fontsize=20)
plt.yticks(fontsize=20)
ax.collections[0].colorbar.ax.tick_params(labelsize=20)
ax.collections[0].colorbar.set_label('Metric (%)', size=20)
plt.title('Braking Rate Heatmap', fontsize=20)
plt.tight_layout()
if len(sys.argv) > 1 and "pgf" == sys.argv[1]:
    plt.savefig('casc_braking_heatmap.pgf', bbox_inches='tight')
else:
    plt.show()
