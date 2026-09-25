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
group_names = ['g. s. 1', 'g. s. 4', 'g. s. 8', 'g. s. 32', 'g. s. 64']
colors = ['#93324F', '#ad4c69', '#c86c89', '#e28ca9', '#fdacc9']

# Values for each group
data_means = [
    [80.16666666666667, 8.323973818931753, 8.634066666666667, 0.0, 0.46666666666666673],
    [98.92, 6.8507592449954995, 6.884740000000001, 0.0, 0.6399999999999999],
    [99.02, 6.748225098809601, 6.78014, 0.0, 0.9200000000000002],
    [99.1, 6.699368107513076, 6.729080000000001, 0.0, 0.8799999999999999],
    [99.06, 6.732717576255203, 6.7602, 0.0, 0.8200000000000001]
]
# Standard deviations (set to None or 0 to remove error bars)
data_std_dev = [
    [4.5762672804614715, 0.5320135828153166, 0.48771506253367114, 0.0, 0.1247219128924647],
    [0.3600000000000004, 0.04306539704627937, 0.046315984281887074, 0.0, 0.20591260281974003],
    [0.14696938456698774, 0.03825951670738865, 0.03399044571640708, 0.0, 0.1469693845669907],
    [0.22803508501982833, 0.009726322339331104, 0.010433676245695883, 0.0, 0.2315167380558045],
    [0.11999999999999982, 0.052101241232835646, 0.04947771215406017, 0.0, 0.11661903789690603]
]

bar_width = 0.08

categories = ['success rate']
means = np.array(data_means)[:, 0:1]
# means = ((np.array(means) - 75) / 25 ) ** 2
# std_mean = np.abs(2 * (np.array(means) - 75) / (25 * 25))
std_dev = np.array(data_std_dev)[:, 0:1]
# std_dev = std_mean * np.array(std_dev)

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
ax1.set_ylim((75, 100))
# ticks = [75, 80, 85, 90, 95, 98, 99, 100]
# tick_positions = [((t - 75) / 25) ** 2 for t in ticks]
# ax1.set_yticks(tick_positions, ticks)
ax1.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax1.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
ax1.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.0f'))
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
ax2.set_ylim((6, 9))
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
group_names = ['g. s. 1', 'g. s. 4', 'g. s. 8', 'g. s. 32', 'g. s. 64']
# Combine all bar objects and create single legend
all_bars = bars1 + bars2 + bars3
legend_ax.legend(
    handles=all_bars,
    labels=group_names,
    loc='upper center',
    ncol=3,  # One column per group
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
