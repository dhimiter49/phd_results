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
    2, 8, height_ratios=[8, 1], width_ratios=[1, 1, 1, 1, 1, 0.65, 1, 0.7],
    hspace=0.15, wspace=0.6
)

# Sample data
data_categories = [
    'return', 'TTG', 'success rate',
    'col. rate',
    'col. speed', 'col. agent speed',
    'col. area',
    'braking'
]
group_names = [
    'SAC', 'ProDMP', 'MPC-SH-uncert', "MPC-SH", "MPC-SH-AD",
    "ProDMP-MPC-SH-uncert", "ProDMP-MPC-SH", "ProDMP-MPC-SH-AD", "ProDMP-MPC-SH-AD-Prox"
]
colors = [
    '#50b07b', '#dd7c99', '#719fff', '#7dafe7', '#88c0d0',
    '#E39F64', '#DB804E', '#BB602E', '#9B400E'
]

# 'MPC-uncert' '#618FCF'
# 'ProDMP-MPC' '#ecbe7b'

# Values for each group
data_means = [
    [1.56, 6.44, 39.3, 19.6, 1.74, 0.94, 7.89, 0],
    [6.38, 8.39, 62.28, 11.74, 1.01, 0.98, 8.13, 0],
    # [-5.45, 7.84, 32.3, 22.3, 1.27, 0, 5.19, 4083.7],  # MPC uncert
    [1.94, 7.48, 57.5, 20.8, 1.27, 0, 6.18, 202.8],
    [1.91, 6.94, 57.2, 42.0, 1.24, 0.85, 5.69, 49.8],
    [2.45, 7.5, 66.6, 28.1, 1.25, 0.44, 8.63, 248.4],
    # [4.96, 8.16, 58.94, 14.44, 1.12, 0.86, 7.89, 51.22],  # ProDMP-MPC
    [3.33, 7.77, 49.44, 17.3, 1.28, 0., 5.95, 21.36],
    [5.55, 8.17, 61.86, 12.38, 1.14, 0.69, 7.14, 9.82],
    [6.05, 8.47, 62.9, 2.2, 1.16, 0.66, 3.7, 1.36],  # sc1 d0.46
    # [5.34, 8.66, 55.54, 11.36, 1.27, 0.01, 6.25, 14.8]  # sc1 d0.44 relax
    # [5.91, 8.17, 79.74, 10., 1.32, 0.61, 6.64, 11.14]  # sc0.5 d0.46
    # [5.24, 8.52, 69.1, 2.63, 1.26, 0.68, 3.51, 1.35]  # sc1 d0.46 noise
    [5.3, 8.02, 82.06, 9.5, 1.16, 0.64, 2.63, 3.18]  # sc1 d0.46 Cc0.5
]
# Standard deviations (set to None or 0 to remove error bars)
data_std_dev = [
    [0.52, 0.29, 1.94, 4.38, 0.08, 0.02, 0.9, None],
    [0.25, 0.13, 2.2, 0.74, 0.03, 0.01, 0.73, None],
    # [None, None, None, None, None, None, None, None],
    [None, None, None, None, None, None, None, None],
    [None, None, None, None, None, None, None, None],
    [None, None, None, None, None, None, None, None],
    # [0.33, 0.11, 3.74, 2.63, 0.02, 0.03, 0.71, 7.28],  # ProDMP-MPC
    [0.25, 0.08, 0.51, 0.97, 0.01, None, 0.42, 1.16],
    [0.35, 0.17, 2.05, 3.23, 0.04, 0.04, 1.19, 1.93],
    [0.4, 0.06, 1.62, 0.23, 0.1, 0.03, 0.66, 1.36],  # sc1 d0.46
    # [0.34, 0.11, 2.33, 1.14, 0.01, 0.01, 0.23, 1.6],  # sc1 d0.44 relax
    # [0.22, 0.09, 1.56, 0.44, 0.06, 0.04, 1.69, 0.38],  # sc0.5 d0.46
    # [0.15, 0.03, 2.37, 0.58, 0.05, 0.06, 1.44, 0.457],  # sc1 d0.46 noise
    [0.38, 0.07, 1.10, 1., 0.05, 0.02, 0.31, 0.248],  # sc1 d0.46 Cc0.5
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
            capsize=1,
            error_kw={"elinewidth": 0.6},
            label=group_names[group_idx] if category_idx == 0 else ""
        )
        if category_idx == 0:
            bars1.append(bar[0])
ax1.set_xlim((-bar_width / 2, bar_width * n_groups - bar_width / 2))
ax1.set_ylim((30, 84))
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
            capsize=1,
            error_kw={"elinewidth": 0.6},
            label=group_names[group_idx] if category_idx == 0 else ""
        )
        if category_idx == 0:
            bars2.append(bar[0])
ax2.set_xlim((-bar_width / 2, bar_width * n_groups - bar_width / 2))
ax2.set_ylim((0, 7))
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
            capsize=1,
            error_kw={"elinewidth": 0.6},
            label=group_names[group_idx] if category_idx == 0 else ""
        )
        if category_idx == 0:
            bars2.append(bar[0])
ax3.set_xlim((-bar_width / 2, bar_width * n_groups - bar_width / 2))
ax3.set_ylim((6, 8.6))
ax3.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax3.invert_yaxis()
ax3.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
ax3.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.1f'))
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
            capsize=1,
            error_kw={"elinewidth": 0.6},
            label=group_names[group_idx] if category_idx == 0 else ""
        )
        if category_idx == 0:
            bars4.append(bar[0])
ax4.set_xlim((-bar_width / 2, bar_width * n_groups - bar_width / 2))
ax4.set_ylim((0, 45))
ax4.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax4.invert_yaxis()
ax4.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
ax4.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.0f'))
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
            capsize=1,
            error_kw={"elinewidth": 0.6},
            label=group_names[group_idx] if category_idx == 0 else ""
        )
        if category_idx == 0:
            bars5.append(bar[0])
ax5.set_xlim((-bar_width / 2, bar_width * n_groups - bar_width / 2))
ax5.set_ylim((0.9, 1.9))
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
means = np.array(data_means)[[0, 1, 3, 4, 6, 7, 8], 5:6]
std_dev = np.array(data_std_dev)[[0, 1, 3, 4, 6, 7, 8], 5:6]


group_names = [
    'SAC', 'ProDMP', "MPC-SH", "MPC-SH-AD",
    "ProDMP-MPC-SH", "ProDMP-MPC-SH-AD", "ProDMP-MPC-SH-AD-Prox"
]
colors = [
    '#50b07b', '#dd7c99', '#7dafe7', '#88c0d0', '#DB804E', '#BB602E', '#9B400E'
]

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
            capsize=1,
            error_kw={"elinewidth": 0.6},
            label=group_names[group_idx] if category_idx == 0 else ""
        )
        if category_idx == 0:
            bars6.append(bar[0])
ax6.set_xlim((-bar_width / 2, bar_width * n_groups - bar_width / 2))
ax6.set_ylim((0, 1.1))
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


categories = ['col. area']
means = np.array(data_means)[:, 6:7]
std_dev = np.array(data_std_dev)[:, 6:7]

group_names = [
    'SAC', 'ProDMP', 'MPC-SH-uncert', "MPC-SH", "MPC-SH-AD",
    "ProDMP-MPC-SH-uncert", "ProDMP-MPC-SH", "ProDMP-MPC-SH-AD", "ProDMP-MPC-SH-AD-Prox"
]
colors = [
    '#50b07b', '#dd7c99', '#719fff', '#7dafe7', '#88c0d0',
    '#E39F64', '#DB804E', '#BB602E', '#9B400E'
]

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
            capsize=1,
            error_kw={"elinewidth": 0.6},
            label=group_names[group_idx] if category_idx == 0 else ""
        )
        if category_idx == 0:
            bars7.append(bar[0])
ax7.set_xlim((-bar_width / 2, bar_width * n_groups - bar_width / 2))
ax7.set_ylim((0, 12))
ax7.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax7.invert_yaxis()
ax7.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
ax7.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.0f'))
ax7.set_xticks(index + bar_width * (n_groups - 1) / 2, ['col. area ($\\downarrow$)'])
ax7.grid(axis='y', linestyle='--', alpha=0.7)
ax7.set_ylabel('%', rotation=0)
ax7.yaxis.set_label_coords(-0.2, 1.02)


categories = ['braking']
means = np.array(data_means)[2:, 7:8]
std_dev = np.array(data_std_dev)[2:, 7:8]

group_names = [
    'MPC-SH-uncert', "MPC-SH", "MPC-SH-AG",
    "ProDMP-MPC-SH-uncert", "ProDMP-MPC-SH",
    "ProDMP-MPC-SH-AD", "ProDMP-MPC-SH-AD-Prox"
]
colors = [
    '#719fff', '#7dafe7', '#88c0d0', '#E39F64', '#DB804E', '#BB602E', '#9B400E'
]

n_categories = len(categories)
n_groups = len(group_names)
index = np.arange(n_categories)

ax8 = plt.subplot(gs[7])
bars8 = []
for group_idx in range(n_groups):
    # Loop over categories
    for category_idx in range(n_categories):
        bar = ax8.bar(
            index[category_idx] + group_idx * bar_width,
            means[group_idx][category_idx],
            bar_width,
            color=colors[group_idx],
            yerr=std_dev[group_idx][category_idx],
            capsize=1,
            error_kw={"elinewidth": 0.6},
            label=group_names[group_idx] if category_idx == 0 else ""
        )
        if category_idx == 0:
            bars8.append(bar[0])
ax8.set_xlim((-bar_width / 2, bar_width * n_groups - bar_width / 2))
ax8.set_yscale('log')
ax8.set_ylim((1, 4500))
ax8.set_yticks([1, 40, 100, 200, 4000])
ax8.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax8.invert_yaxis()
# ax8.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
ax8.yaxis.set_major_formatter(
    lambda x, _: f"{x:.0e}".replace("e+0", "e").replace("e+", "e")
)
ax8.set_xticks(index + bar_width * (n_groups - 1) / 2, ['braking ($\\downarrow$)'])
ax8.grid(axis='y', linestyle='--', alpha=0.4)
ax8.set_ylabel('%', rotation=0)
ax8.yaxis.set_label_coords(-0.2, 1.02)


legend_ax = plt.subplot(gs[1, :])
legend_ax.axis('off')  # Hide axes

group_names = [
    'SAC', 'ProDMP', 'MPC-SH-uncert', "MPC-SH", "MPC-SH-AD",
    "ProDMP-MPC-SH-uncert", "ProDMP-MPC-SH",
    "ProDMP-MPC-SH-AD", "ProDMP-MPC-SH-AD-Prox"
]
# Combine all bar objects and create single legend
all_bars = bars1 + bars2 + bars3 + bars4 + bars5 + bars6 + bars7
legend_ax.legend(
    handles=all_bars,
    labels=group_names,
    loc='upper center',
    ncol=len(group_names) // 2 + 1,  # One column per group
    bbox_to_anchor=(0.5, 0.2),
    frameon=False,
    handletextpad=0.2,
    columnspacing=0.1,
    fontsize=5.5,
)

# Customize the plot
# plt.title('Performance')
# plt.xlabel('Categories')

# Show the plot
if len(sys.argv) > 1 and "pgf" == sys.argv[1]:
    plt.savefig('temp.pgf', bbox_inches='tight')
else:
    plt.show()
