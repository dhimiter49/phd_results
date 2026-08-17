import matplotlib
import matplotlib.gridspec as gridspec
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np
import sys

font = {'family': 'normal', 'size': 7}

matplotlib.rc('font', **font)

if len(sys.argv) > 1 and "pgf" == sys.argv[1]:
    matplotlib.use("pgf")
    matplotlib.rcParams.update({
        "pgf.texsystem": "pdflatex",
        'font.family': 'serif',
        'text.usetex': True,
        'pgf.rcfonts': False,
        'pgf.preamble': r'\usepackage{amsmath}\usepackage{amssymb}',
    })

fig = plt.figure(figsize=(6, 1.2))
gs = gridspec.GridSpec(
    2, 7, height_ratios=[8, 1], width_ratios=[1, 1, 1, 1, 1, 1, 0.7],
    hspace=0.15, wspace=0.6
)

# Sample data
data_categories = [
    'return', 'TTG', 'success rate',
    'col. rate',
    'col. speed', 'col. agent speed',
    'braking'
]
group_names = [
    'GA3C-CADRL', 'SAC', 'ProDMP', 'MPC-SH', 'MPC-SH-uncert', "MPC-SH-relax",
    'ProDMP-MPC-SH', 'ProDMP-MPC-SH-AD', 'ProDMP-MPC-SH-AD-Prox'
]
colors = [
    '#b99aff', '#50b07b', '#dd7c99', '#719fff', '#7dafe7', '#88c0d0', '#DB804E',
    '#BB602E', '#9B400E'
]


# Values for each group
data_means = [
    [0.95, 7.36, 99.84, 0.04, 1, 1, 0],  # GA3C-CADRL
    [0.45, 6.65, 71.43, 19.75, 1.38, 0.97, 0],  # SAC
    [0.77, 12.75, 77.98, 0.04, 0.42, 0.59, 0],  # ProDMP
    [-1.17, 5.3, 47.2, 50.95, 1.07, 0.91, 56.67],  # MPC-SH
    [0.29, 8.56, 95.92, 0, 0, 0, 111.44],  # MPC-SH-uncert
    [-0.05, 8.26, 97.89, 0, 0, 0, 113.47],  # MPC-SH-relax
    [0.69, 13.06197, 74.304, 0.49, 0.40, 0.20976, 1.216],  # ProDMP-MPC-SH
    # [0.61, 14.72, 62.51, 0, 0, 0, 20.26],  # ProDMP-MPC
    [0.71, 13.61, 71.72, 0.0, 0., 0., 0.05],  # ProDMP-MPC-SH-AD
    [-1.336, 7.913, 69.544, 28.816, 0.902, 0.59, 80.888]  # ProDMP-MPC-SH-AD-Prox
    # [0.64855, 13.1408, 76.504, 0.0 , 0.0 , 0.0 , 2.6426],  # ProDMP-MPC-SH-AD-relax0.8
    # [0.709, 13.307, 72.62, 0.0 , 0.0 , 0.0 , 0.136]  # ProDMP-MPC-SH-AD sc0.5
    # [0.7616, 12.268, 79.95, 0.0107, 0.086, 0.043, 0.336]  # ProDMP-MPC-SH-AD-noise

    # [0.74, 12.0082, 82.22, 0.496 , 0.701, 0.385, 0.064]  # ProDMP-MPC-SH-AD0.41-ORCA1.2
    # ProDMP-MPC-SH-AD0.41-ORCA1.2-Cc0.5
    # [0.74, 12.0082, 82.22, 0.496 , 0.701, 0.385, 0.064]
]
# Standard deviations (set to None or 0 to remove error bars)
data_std_dev = [
    [None, None, None, None, None, None, None],
    [0.07, 1.29, 4.59, 5.6, 0.13, 0.01, None],
    [0.04, 0.52, 4.26, 0.35, 0.47, 0.48, None],
    [None, None, None, None, None, None, None],
    [None, None, None, None, None, None, None],
    [None, None, None, None, None, None, None],
    [0.0388, 0.80975, 5.257, 0.94184, 0.4967, 0.26, 2.14],
    # [0.03, 0.43, 4.41, 0.06, 0.53, 0.29, 4.53],
    [0.05, 0.66, 5.26, None, None, None, 0.0465],
    [0.237, 0.41, 7.333, 7.116, 0.029, 0.007, 11.33]  # ProDMP-MPC-SH-AD-Prox
    # [0.059486, 0.78, 5.9576, 0.0 , 0.0 , 0.0 , 0.727]  # ProDMP-MPC-SH-AD-relax0.8
    # [0.074, 0.7985, 7.575, 0.0 , 0.0 , 0.0 , 0.099]  # ProDMP-MPC-SH-AD sc0.5
    # [0.022, 0.508, 3.7356, 0.021333, 0.1726, 0.0863, 0.349]  # ProDMP-MPC-SH-AD-noise

    # [0.0563, 0.7082, 5.3247, 0.492, 0.57858, 0.3187, 0.097]
    # [0.0563, 0.7082, 5.3247, 0.492, 0.57858, 0.3187, 0.097]
]

bar_width = 0.08

categories = ['success rate']
means = np.array(data_means)[:, 2:3]
std_dev = np.array(data_std_dev)[:, 2:3]

n_categories = len(categories)
n_groups = len(group_names)
index = np.arange(n_categories)

ax1 = plt.subplot(gs[0])
bars1 = []
for group_idx in range(n_groups):
    # Loop over categories
    for category_idx in range(n_categories):
        bar = ax1.bar(
            index[category_idx] + group_idx * bar_width,  # Position
            means[group_idx][category_idx],              # Value
            bar_width,
            color=colors[group_idx],
            yerr=std_dev[group_idx][category_idx],        # Error bar (0 = no bar)
            capsize=1.5,
            error_kw={"elinewidth": 0.8},
            label=group_names[group_idx] if category_idx == 0 else ""
        )
        if category_idx == 0:
            bars1.append(bar[0])
ax1.set_xlim((-bar_width / 2, bar_width * n_groups - bar_width / 2))
ax1.set_ylim((40, 102))
ax1.set_yticks([40, 50, 60, 70, 80, 90, 100])
ax1.tick_params(axis='y', which='both', labelsize=6, pad=0)
ax1.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
ax1.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.0f'))
ax1.set_xticks(index + bar_width * (n_groups - 1) / 2, ['suc. rate ($\\uparrow$)'])
ax1.grid(axis='y', linestyle='--', alpha=0.7)
ax1.set_ylabel('%', rotation=0)
ax1.yaxis.set_label_coords(-0.2, 1.02)


categories = ['return']
means = np.array(data_means)[:, 0:1]
std_dev = np.array(data_std_dev)[:, 0:1]

n_categories = len(categories)
n_groups = len(group_names)
index = np.arange(n_categories)

ax2 = plt.subplot(gs[1])
bars2 = []
for group_idx in range(n_groups):
    # Loop over categories
    for category_idx in range(n_categories):
        bar = ax2.bar(
            index[category_idx] + group_idx * bar_width,
            means[group_idx][category_idx],
            bar_width,
            color=colors[group_idx],
            yerr=std_dev[group_idx][category_idx],
            capsize=1.5,
            error_kw={"elinewidth": 0.8},
            label=group_names[group_idx] if category_idx == 0 else ""
        )
        if category_idx == 0:
            bars2.append(bar[0])
ax2.set_xlim((-bar_width / 2, bar_width * n_groups - bar_width / 2))
ax2.set_ylim((-1.5, 1.2))
ax2.tick_params(axis='y', which='both', labelsize=6, pad=0)
ax2.yaxis.set_major_locator(ticker.MaxNLocator(integer=True))
ax2.set_xticks(index + bar_width * (n_groups - 1) / 2, ['return ($\\uparrow$)'])
ax2.grid(axis='y', linestyle='--', alpha=0.7)
ax2.set_ylabel('$\\mathbb{R}$', rotation=0)
ax2.yaxis.set_label_coords(-0.2, 1.02)


categories = ['TTG']
means = np.array(data_means)[:, 1:2]
std_dev = np.array(data_std_dev)[:, 1:2]

n_categories = len(categories)
n_groups = len(group_names)
index = np.arange(n_categories)

ax3 = plt.subplot(gs[2])
bars3 = []
for group_idx in range(n_groups):
    # Loop over categories
    for category_idx in range(n_categories):
        bar = ax3.bar(
            index[category_idx] + group_idx * bar_width,
            means[group_idx][category_idx],
            bar_width,
            color=colors[group_idx],
            yerr=std_dev[group_idx][category_idx],
            capsize=1.5,
            error_kw={"elinewidth": 0.8},
            label=group_names[group_idx] if category_idx == 0 else ""
        )
        if category_idx == 0:
            bars2.append(bar[0])
ax3.set_xlim((-bar_width / 2, bar_width * n_groups - bar_width / 2))
ax3.set_ylim((5, 18))
ax3.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax3.invert_yaxis()
ax3.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
ax3.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.0f'))
ax3.set_xticks(index + bar_width * (n_groups - 1) / 2, ['TTG ($\\downarrow$)'])
ax3.grid(axis='y', linestyle='--', alpha=0.7)
ax3.set_ylabel('[s]', rotation=0)
ax3.yaxis.set_label_coords(-0.2, 1.02)


categories = ['col. rate']
means = np.array(data_means)[:, 3:4]
std_dev = np.array(data_std_dev)[:, 3:4]

n_categories = len(categories)
n_groups = len(group_names)
index = np.arange(n_categories)

ax4 = plt.subplot(gs[3])
bars4 = []
for group_idx in range(n_groups):
    # Loop over categories
    for category_idx in range(n_categories):
        bar = ax4.bar(
            index[category_idx] + group_idx * bar_width,
            means[group_idx][category_idx],
            bar_width,
            color=colors[group_idx],
            yerr=std_dev[group_idx][category_idx],
            capsize=1.5,
            error_kw={"elinewidth": 0.8},
            label=group_names[group_idx] if category_idx == 0 else ""
        )
        if category_idx == 0:
            bars4.append(bar[0])
ax4.set_xlim((-bar_width / 2, bar_width * n_groups - bar_width / 2))
ax4.set_yscale('log')
ax4.set_ylim((0, 55))
ax4.set_yticks([0.1, 1, 10, 20, 50])
ax4.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax4.invert_yaxis()
ax4.get_yaxis().set_major_formatter(
    lambda x, _: '0' if x == 0 else f'{int(x)}' if x == int(x) else f'{x:.1f}'
)
ax4.set_xticks(index + bar_width * (n_groups - 1) / 2, ['col. rate ($\\downarrow$)'])
ax4.grid(axis='y', linestyle='--', alpha=0.7)
ax4.set_ylabel('%', rotation=0)
ax4.yaxis.set_label_coords(-0.2, 1.02)


categories = ['col. speed']
means = np.array(data_means)[:, 4:5]
std_dev = np.array(data_std_dev)[:, 4:5]

n_categories = len(categories)
n_groups = len(group_names)
index = np.arange(n_categories)

ax5 = plt.subplot(gs[4])
bars5 = []
for group_idx in range(n_groups):
    # Loop over categories
    for category_idx in range(n_categories):
        bar = ax5.bar(
            index[category_idx] + group_idx * bar_width,
            means[group_idx][category_idx],
            bar_width,
            color=colors[group_idx],
            yerr=std_dev[group_idx][category_idx],
            capsize=1.5,
            error_kw={"elinewidth": 0.8},
            label=group_names[group_idx] if category_idx == 0 else ""
        )
        if category_idx == 0:
            bars5.append(bar[0])
ax5.set_xlim((-bar_width / 2, bar_width * n_groups - bar_width / 2))
ax5.set_ylim((0, 1.8))
ax5.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax5.invert_yaxis()
ax5.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
ax5.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.1f'))
ax5.set_xticks(
    index + bar_width * (n_groups - 1) / 2,
    ['$\\vert\\vert\\dot{p}-\\dot{p}_c\\vert\\vert$ ($\\downarrow$)']
)
ax5.grid(axis='y', linestyle='--', alpha=0.7)
ax5.set_ylabel('[m/s]', rotation=0)
ax5.yaxis.set_label_coords(-0.2, 1.02)


categories = ['col. agent speed']
means = np.array(data_means)[:, 5:6]
std_dev = np.array(data_std_dev)[:, 5:6]

n_categories = len(categories)
n_groups = len(group_names)
index = np.arange(n_categories)

ax6 = plt.subplot(gs[5])
bars6 = []
for group_idx in range(n_groups):
    # Loop over categories
    for category_idx in range(n_categories):
        bar = ax6.bar(
            index[category_idx] + group_idx * bar_width,
            means[group_idx][category_idx],
            bar_width,
            color=colors[group_idx],
            yerr=std_dev[group_idx][category_idx],
            capsize=1.5,
            error_kw={"elinewidth": 0.8},
            label=group_names[group_idx] if category_idx == 0 else ""
        )
        if category_idx == 0:
            bars6.append(bar[0])
ax6.set_xlim((-bar_width / 2, bar_width * n_groups - bar_width / 2))
ax6.set_ylim((0, 1.2))
ax6.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax6.invert_yaxis()
ax6.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
ax6.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.1f'))
ax6.set_xticks(
    index + bar_width * (n_groups - 1) / 2,
    ['$\\vert\\vert\\dot{p}\\vert\\vert$ ($\\downarrow$)']
)
ax6.grid(axis='y', linestyle='--', alpha=0.7)
ax6.set_ylabel('[m/s]', rotation=0)
ax6.yaxis.set_label_coords(-0.2, 1.02)

categories = ['braking']
means = np.array(data_means)[3:, 6:7]
std_dev = np.array(data_std_dev)[3:, 6:7]

group_names = [
    'MPC-SH', 'MPC-SH-uncert', "MPC-SH-relax", "ProDMP-MPC-SH", "ProDMP-MPC-SH-AD",
    "ProDMP-MPC-SH-AD-Prox"
]

colors = ['#719fff', '#7dafe7', '#88c0d0', '#DB804E', '#BB602E', '#9B400E']

n_categories = len(categories)
n_groups = len(group_names)
index = np.arange(n_categories)

ax7 = plt.subplot(gs[6])
bars7 = []
for group_idx in range(n_groups):
    # Loop over categories
    for category_idx in range(n_categories):
        bar = ax7.bar(
            index[category_idx] + group_idx * bar_width,
            means[group_idx][category_idx],
            bar_width,
            color=colors[group_idx],
            yerr=std_dev[group_idx][category_idx],
            capsize=1.5,
            error_kw={"elinewidth": 0.8},
            label=group_names[group_idx] if category_idx == 0 else ""
        )
        if category_idx == 0:
            bars7.append(bar[0])
ax7.set_xlim((-bar_width / 2, bar_width * n_groups - bar_width / 2))
ax7.set_yscale('log')
ax7.set_ylim((0, 120))
ax7.set_yticks([1, 10, 60, 120])
ax7.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax7.invert_yaxis()
# ax7.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
# ax7.yaxis.set_major_formatter(
#     lambda x, _: f"{x:.0e}".replace("e+0", "e").replace("e+", "e")
# )
ax7.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.0f'))
ax7.set_xticks(index + bar_width * (n_groups - 1) / 2, ['braking ($\\downarrow$)'])
ax7.grid(axis='y', linestyle='--', alpha=0.4)
ax7.set_ylabel('%', rotation=0)
ax7.yaxis.set_label_coords(-0.2, 1.02)

legend_ax = plt.subplot(gs[1, :])
legend_ax.axis('off')  # Hide axes

group_names = [
    'GA3C-CADRL', 'SAC', 'ProDMP', 'MPC-SH', 'MPC-SH-uncert', 'MPC-SH-relax',
    'ProDMP-MPC-SH', 'ProDMP-MPC-SH-AD', 'ProDMP-MPC-SH-AD-Prox'
]

# Combine all bar objects and create single legend
all_bars = bars1 + bars2 + bars3 + bars4 + bars5 + bars6 + bars7
legend_ax.legend(
    handles=all_bars,
    labels=group_names,
    loc='upper center',
    ncol=len(group_names) // 2 + 1,  # One column per group
    bbox_to_anchor=(0.5, 0.),
    frameon=False,
    handletextpad=0.2,
    columnspacing=0.1,
    fontsize=6,
)

# Customize the plot
# plt.title('Performance')
# plt.xlabel('Categories')

# Show the plot
if len(sys.argv) > 1 and "pgf" == sys.argv[1]:
    plt.savefig('temp.pgf', bbox_inches='tight')
else:
    plt.show()
