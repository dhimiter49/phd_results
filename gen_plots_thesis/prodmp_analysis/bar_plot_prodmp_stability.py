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

fig = plt.figure(figsize=(4, 2.5))
gs = gridspec.GridSpec(
    2, 3, height_ratios=[4.5, 1], width_ratios=[1, 1, 1],
    hspace=0.01, wspace=0.5
)

# Sample data
data_categories = ['success rate', 'TTG', 'col. rate']
group_names = [
    'stab. 0',
    # 'stab. 0.1',
    'stab. 0.3', 'stab. 0.5', 'stab. 1.0', 'stab. 1.5', 'stab. 2.0'
]
colors = ['#802040', '#963655', '#ad4c69', '#c86c89', '#e28ca9', '#fdacc9']

# Values for each group
data_means = [
    [99.1, 6.699368107513076, 6.729080000000001, 0.0, 0.8799999999999999],
    # [99.32, 6.643842396435231, 6.666640000000001, 0.0, 0.68],
    [99.06, 6.6337664988324905, 6.665440000000001, 0.0, 0.9200000000000002],
    [99.18, 6.622515625055669, 6.6503, 0.0, 0.82],
    [99.28, 6.645200382615306, 6.66936,  0.0, 0.72],
    [99.46, 6.661081452187832, 6.67912, 0.0, 0.5399999999999999],
    [99.22, 6.661889726607887, 6.68794, 0.0, 0.78]
]
# Standard deviations (set to None or 0 to remove error bars)
data_std_dev = [
    [0.22803508501982833, 0.009726322339331104, 0.010433676245695883, 0.0, 0.2315167380558045],
    # [0.11661903789690571, 0.028286046402081527, 0.03111235124512442, 0.0, 0.11661903789690603],
    [0.16248076809271872, 0.026285180055262945, 0.022351429484486915, 0.0, 0.19390719429665315],
    [0.27129319932500956, 0.03295355638246361, 0.02358092449417555, 0.0, 0.2712931993250107],
    [0.2638181191654598, 0.02823100666035918, 0.028827042859093738, 0.0, 0.2638181191654584],
    [0.13564659966250603, 0.020260929705720108, 0.019247794678871798, 0.0, 0.13564659966250536],
    [0.172046505340853, 0.01830330114316198, 0.016636898749466583, 0.0, 0.17204650534085256],
]

bar_width = 0.08

categories = ['success rate']
means = np.array(data_means)[:, 0:1]
std_dev = np.array(data_std_dev)[:, 0:1]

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
ax1.set_ylim((98, 100))
ax1.tick_params(axis='y', which='both', labelsize=6, pad=0)
ax1.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
ax1.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.1f'))
ax1.set_xticks(index + bar_width * (n_groups - 1) / 2, ['suc. rate ($\\uparrow$)'])
ax1.grid(axis='y', linestyle='--', alpha=0.7)
ax1.set_ylabel('%', rotation=0)
# ax1.spines['right'].set_visible(False)
# ax1.spines['top'].set_visible(False)
ax1.yaxis.set_label_coords(-0.2, 1.1)


categories = ['TTG']
means = np.array(data_means)[:, 1:2]
std_dev = np.array(data_std_dev)[:, 1:2]
means_ = np.array(data_means)[:, 2:3]
std_dev_ = np.array(data_std_dev)[:, 2:3]
means_ -= means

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
        bar_ = ax2.bar(
            index[category_idx] + group_idx * bar_width,
            means_[group_idx][category_idx],
            bar_width - 0.005,
            bottom=means[group_idx][category_idx],
            edgecolor=colors[group_idx],  # Outline color
            facecolor='none',              # Hollow (transparent) fill
            linewidth=1.2,                # Outline thickness
            # yerr=std_dev_[group_idx][category_idx],
            capsize=1.5,
            error_kw={"elinewidth": 0.8}
        )
        if category_idx == 0:
            bars2.append(bar[0])
            bars2.append(bar_[0])
ax2.set_xlim((-bar_width / 2, bar_width * n_groups - bar_width / 2))
ax2.set_ylim((6.2, 7))
ax2.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax3.invert_yaxis()
ax2.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
ax2.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.1f'))
ax2.set_xticks(index + bar_width * (n_groups - 1) / 2, ['TTG ($\\downarrow$)'])
ax2.grid(axis='y', linestyle='--', alpha=0.7)
ax2.set_ylabel('[s]', rotation=0)
ax2.yaxis.set_label_coords(-0.2, 1.1)


categories = ['col. rate']
means = np.array(data_means)[:, 3:4]
std_dev = np.array(data_std_dev)[:, 3:4]
means_ = np.array(data_means)[:, 4:5]
std_dev_ = np.array(data_std_dev)[:, 4:5]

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
        bar_ = ax3.bar(
            index[category_idx] + group_idx * bar_width,
            means_[group_idx][category_idx],
            bar_width - 0.005,
            bottom=means[group_idx][category_idx],
            edgecolor=colors[group_idx],  # Outline color
            facecolor='none',              # Hollow (transparent) fill
            linewidth=1.2,                # Outline thickness
            # yerr=std_dev_[group_idx][category_idx],
            capsize=1.5,
            error_kw={"elinewidth": 0.8}
        )
        if category_idx == 0:
            bars3.append(bar[0])
            bars3.append(bar_[0])
ax3.set_xlim((-bar_width / 2, bar_width * n_groups - bar_width / 2))
# ax3.set_yscale('log')
ax3.set_ylim((0, 1.5))
# ax3.set_yticks([0.01, 0.1, 0.2, 0.5, 1, 4, 8])

ax3.get_yaxis().set_major_formatter(
    lambda x, _: '0' if x == 0 else f'{int(x)}' if x == int(x) else f'{x:.1f}'
)
ax3.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax3.set_ylim((0, 8.4))
# ax3.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax3.invert_yaxis()
# ax3.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
# ax3.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.1f'))
ax3.set_xticks(index + bar_width * (n_groups - 1) / 2, ['col. rate ($\\downarrow$)'])
ax3.grid(axis='y', linestyle='--', alpha=0.7)
ax3.set_ylabel('%', rotation=0)
ax3.yaxis.set_label_coords(-0.2, 1.1)

legend_ax = plt.subplot(gs[1, :])
legend_ax.axis('off')  # Hide axes
group_names = [
    'stab. 0',
    # 'stab. 0.1',
    'stab. 0.3', 'stab. 0.5', 'stab. 1.0', 'stab. 1.5', 'stab. 2.0'
]
# Combine all bar objects and create single legend
all_bars = bars1 + bars2 + bars3
legend_ax.legend(
    handles=all_bars,
    labels=group_names,
    loc='upper center',
    ncol=len(group_names) // 2,  # One column per group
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
