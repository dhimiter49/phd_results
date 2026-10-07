import matplotlib
import matplotlib.gridspec as gridspec
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np
import sys

font = {'family': 'normal', 'size': 8}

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

fig = plt.figure(figsize=(6, 1.6))
gs = gridspec.GridSpec(
    2, 8, height_ratios=[8, 1], width_ratios=[1, 1, 1, 1, 1, 1, 1, 1],
    hspace=0.3, wspace=2.0
)

# Sample data
data_categories = [
    'return', 'TTG', 'success rate',
    'col. rate',
    'col. speed', 'col. agent speed',
    'col. area',
    'braking'
]
group_names = ['$r_u=0$', '$r_u=0.2$', '$r_u=0.5$', '$r_u=0.8$', '$r_u=1$']
colors = ['#50b07b', '#70c09b', '#90d0bb', '#b0e0db', '#c0ffeb']

# Values for each group
data_means = [
    [1.0175363789472691,7.461152416356878,53.8,22.6,1.3078571327692294,0.0,5.22,550.8],
    [2.280292836265574,7.495700636942677,62.8,17.9,1.26109017149148,0.0,5.4,337.8],
    [4.115378443366744,7.738730569948188,77.2,11.5,1.2823486992615414,0.10886474736559187,5.79,147.8],
    [3.3199309907420123,7.61469387755102,73.5,20.8,1.2749566044618799,0.7588952009787754,5.81,90.4],
    [1.995831352388858,6.9977430555555555,57.6,41.4,1.2786859630920786,0.9384035066141999,4.65,50.1]
]
# Standard deviations (set to None or 0 to remove error bars)
data_std_dev = [
    [None, None, None, None, None, None, None, None],
    [None, None, None, None, None, None, None, None],
    [None, None, None, None, None, None, None, None],
    [None, None, None, None, None, None, None, None],
    [None, None, None, None, None, None, None, None],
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
ax1.set_ylim((40, 80))
ax1.tick_params(axis='y', which='both', labelsize=6, pad=0)
ax1.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
ax1.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.0f'))
ax1.set_xticks(index + bar_width * (n_groups - 1) / 2, ['suc. rate ($\\uparrow$)'])
ax1.grid(axis='y', linestyle='--', alpha=0.7)
ax1.set_ylabel('%', rotation=0)
# ax1.spines['right'].set_visible(False)
# ax1.spines['top'].set_visible(False)
ax1.yaxis.set_label_coords(-0.2, 1.1)


categories = ['return']
means = np.array(data_means)[:, 0:1]
std_dev = np.array(data_std_dev)[:, 0:1]

n_categories = len(categories)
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
ax2.set_ylim((0, 5))
ax2.tick_params(axis='y', which='both', labelsize=6, pad=2)
ax2.yaxis.set_major_locator(ticker.MaxNLocator(integer=True))
ax2.set_xticks(index + bar_width * (n_groups - 1) / 2, ['return ($\\uparrow$)'])
ax2.grid(axis='y', linestyle='--', alpha=0.7)
ax2.set_ylabel('$\\mathbb{R}$', rotation=0)
ax2.yaxis.set_label_coords(-0.2, 1.1)


categories = ['TTG']
means = np.array(data_means)[:, 1:2]
std_dev = np.array(data_std_dev)[:, 1:2]

n_categories = len(categories)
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
ax3.set_ylim((6, 8.5))
ax3.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax3.invert_yaxis()
ax3.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
ax3.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.1f'))
ax3.set_xticks(index + bar_width * (n_groups - 1) / 2, ['TTG ($\\downarrow$)'])
ax3.grid(axis='y', linestyle='--', alpha=0.7)
ax3.set_ylabel('[s]', rotation=0)
ax3.yaxis.set_label_coords(-0.2, 1.1)


categories = ['col. rate']
means = np.array(data_means)[:, 3:4]
std_dev = np.array(data_std_dev)[:, 3:4]

n_categories = len(categories)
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
# ax4.set_yscale('log')
ax4.set_ylim((5, 50))
# ax4.set_yticks([0.01, 0.5, 1, 6, 40])

ax4.get_yaxis().set_major_formatter(
    lambda x, _: '0' if x == 0 else f'{int(x)}' if x == int(x) else f'{x:.1f}'
)
ax4.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax4.set_ylim((0, 8.4))
# ax4.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax4.invert_yaxis()
# ax4.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
# ax4.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.1f'))
ax4.set_xticks(index + bar_width * (n_groups - 1) / 2, ['col. rate ($\\downarrow$)'])
ax4.grid(axis='y', linestyle='--', alpha=0.7)
ax4.set_ylabel('%', rotation=0)
ax4.yaxis.set_label_coords(-0.2, 1.1)


categories = ['col. speed']
means = np.array(data_means)[:, 4:5]
std_dev = np.array(data_std_dev)[:, 4:5]

n_categories = len(categories)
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
ax5.set_ylim((1.0, 1.4))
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
ax5.yaxis.set_label_coords(-0.2, 1.1)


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
ax6.set_yscale('log')
ax6.set_ylim((0, 1.0))
ax6.set_yticks([0.01, 0.1, 0.8])
ax6.set_yticklabels(['0', '0.1', '0.8'])
ax6.yaxis.set_minor_locator(ticker.NullLocator())
ax6.yaxis.set_minor_formatter(ticker.NullFormatter())
ax6.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax6.invert_yaxis()
# ax6.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
# ax6.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.1f'))
ax6.set_xticks(
    index + bar_width * (n_groups - 1) / 2,
    ['$\\vert\\vert\\dot{p}\\vert\\vert$ ($\\downarrow$)']
)
ax6.grid(axis='y', linestyle='--', alpha=0.7)
ax6.set_ylabel('[m/s]', rotation=0)
ax6.yaxis.set_label_coords(-0.2, 1.1)


categories = ['col. area']
means = np.array(data_means)[:, 6:7]
std_dev = np.array(data_std_dev)[:, 6:7]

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
ax7.set_ylim((0, 10))
ax7.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax7.invert_yaxis()
ax7.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
ax7.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.0f'))
ax7.set_xticks(index + bar_width * (n_groups - 1) / 2, ['col. area ($\\downarrow$)'])
ax7.grid(axis='y', linestyle='--', alpha=0.7)
ax7.set_ylabel('%', rotation=0)
ax7.yaxis.set_label_coords(-0.2, 1.1)

means = np.array(data_means)[:, 7:8]
std_dev = np.array(data_std_dev)[:, 7:8]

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
            capsize=1.5,
            error_kw={"elinewidth": 0.8},
            label=group_names[group_idx] if category_idx == 0 else ""
        )
        if category_idx == 0:
            bars8.append(bar[0])
ax8.set_xlim((-bar_width / 2, bar_width * n_groups - bar_width / 2))
ax8.set_yscale('log')
ax8.set_ylim((0, 600))
ax8.set_yticks([50, 90, 150, 300, 500])
ax8.set_yticklabels(['50', '90', '150', '300', '500'])
ax8.yaxis.set_minor_locator(ticker.NullLocator())
ax8.yaxis.set_minor_formatter(ticker.NullFormatter())
# ax8.get_yaxis().set_major_formatter(ticker.ScalarFormatter())
# ax8.get_yaxis().set_major_formatter(
#     lambda x, _: '0' if x == 0 else f'{int(x)}' if x == int(x) else f'{x:.1f}'
# )
ax8.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax8.invert_yaxis()
# ax8.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
ax8.set_xticks(index + bar_width * (n_groups - 1) / 2, ['braking ($\\downarrow$)'])
ax8.grid(axis='y', linestyle='--', alpha=0.4)
ax8.set_ylabel('%', rotation=0)
ax8.yaxis.set_label_coords(-0.2, 1.1)


legend_ax = plt.subplot(gs[1, :])
legend_ax.axis('off')  # Hide axes
group_names = ['$r_u=0$', '$r_u=0.2$', '$r_u=0.5$', '$r_u=0.8$', '$r_u=1$']
# Combine all bar objects and create single legend
all_bars = bars1 + bars2 + bars3 + bars4 + bars5 + bars6 + bars7
legend_ax.legend(
    handles=all_bars,
    labels=group_names,
    loc='upper center',
    ncol=len(group_names),  # One column per group
    bbox_to_anchor=(0.5, 0.),
    frameon=False,
    # handletextpad=0.5,
    columnspacing=1.5,
    fontsize=9,
)

# Customize the plot
# plt.title('Performance')
# plt.xlabel('Categories')

# Show the plot
if len(sys.argv) > 1 and "pgf" == sys.argv[1]:
    plt.savefig('temp.pgf', bbox_inches='tight')
else:
    plt.show()
