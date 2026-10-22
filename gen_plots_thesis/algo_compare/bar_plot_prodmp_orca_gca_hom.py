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

fig = plt.figure(figsize=(6, 1.8))
gs = gridspec.GridSpec(
    2, 6, height_ratios=[8, 1], width_ratios=[1, 1, 1, 1, 1, 0.7],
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
    'GA3C-CADRL', 'ProDMP-Prox', 'MPC-HS-uncert', 'MPC-HS-relax', "ProDMP-MPC-HS-Prox-Relax",
    "ProDMP-MPC-HS-Prox-Relax-GCA"
]
colors = ['#50b07b', '#dd7c99', '#618FCF', '#719fff', '#ecbe7b', '#DB804E', '#BB602E']

# Values for each group
# return, ttg, ttg_w_to, success, col_not_passive, col_passive, col speed, col agent speed, braking
data_means = [
    [0.9535772593147739, 7.3633333333333235, 7.383519701810427, 99.83999999999999, 0.04, 0.0, 1.0, 1.0, 0.0],
    [0.39208306054653247, 9.133253333333322, 11.57601004408052, 70.87111111111112, 15.38756241016798, 7.963548700943131, 0.984153584413205, 0.8605499683997652, 0.0],

    [0.353923451811398, 8.809093333333319, 9.245028190671439, 95.94666666666667, 0, 0, 0.0, 0.0, 204.14666666666665],
    [0.008607995595203905, 8.509119999999987, 9.145894206549107, 94.13333333333334, 2.666666666666667, 0.0, 0.867505751285315, 0.6300255306810141, 200.07999999999998],

    [0.38772870434036766, 10.57611555555554, 11.084694930937028, 94.03555555555556, 0, 0, 0.0, 0.0, 64.69777777777777 ],
    [0.3987682792716281 , 11.573819999999987 , 12.586678221659808 , 83.94666666666666 , 0.016666666666666666 , 0.0 , 0.27351186117371845 , 0.15239743404225287 , 14.09 ]
 ]
# Standard deviations (set to None or 0 to remove error bars)
data_std_dev = [
    [None, None, None, None, None, None, None, None, None],
    [0.017649859339574962, 0.5606028965187254, 0.5549648242956289, 2.175400062539937, 0.5971614627213083, 0.7972641258330234, 0.004106442577658756, 0.03335253049004951, 0.0],
    [None, None, None, None, None, None, None, None, None],
    [None, None, None, None, None, None, None, None, None],
    [0.29413106630087044, 0.6811756829424401, 0.8577452546777643, 2.7033988666304425, 0, 0, 0.0, 0.0, 36.196118201258905 ],
    [ 0.4246167870221474 , 1.2124486267054815 , 1.7135073327964385 , 10.350295755301989 , 0.02886751345948129 , 0.0 , 0.4737364400256057 , 0.2639600987043088 , 19.232704495785875 ]
]

bar_width = 0.08

categories = ['success rate']
means = np.array(data_means)[:, 3:4]
std_dev = np.array(data_std_dev)[:, 3:4]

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
ax1.set_ylim((65, 100))
ax1.tick_params(axis='y', which='both', labelsize=6, pad=0)
ax1.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
ax1.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.0f'))
ax1.set_xticks(index + bar_width * (n_groups - 1) / 2, ['suc. rate ($\\uparrow$)'])
ax1.grid(axis='y', linestyle='--', alpha=0.7, linewidth=0.5)
ax1.set_ylabel('%', rotation=0)
# ax1.spines['right'].set_visible(False)
# ax1.spines['top'].set_visible(False)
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
ax2.set_ylim((-0.2, 1.2))
ax2.tick_params(axis='y', which='both', labelsize=6, pad=2)
# ax2.yaxis.set_major_locator(ticker.MaxNLocator(integer=True))
ax2.set_xticks(index + bar_width * (n_groups - 1) / 2, ['return ($\\uparrow$)'])
ax2.grid(axis='y', linestyle='--', alpha=0.7, linewidth=0.5)
ax2.set_ylabel('$\\mathbb{R}$', rotation=0)
ax2.yaxis.set_label_coords(-0.2, 1.02)


categories = ['TTG']
means = np.array(data_means)[:, 1:2]
std_dev = np.array(data_std_dev)[:, 1:2]
means_ = np.array(data_means)[:, 2:3]
std_dev_ = np.array(data_std_dev)[:, 2:3]
means_ -= means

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
        bar_ = ax3.bar(
            index[category_idx] + group_idx * bar_width,
            means_[group_idx][category_idx],
            bar_width - 0.01,
            bottom=means[group_idx][category_idx],
            edgecolor=colors[group_idx],  # Outline color
            facecolor='none',              # Hollow (transparent) fill
            linewidth=0.7,                # Outline thickness
            # yerr=std_dev_[group_idx][category_idx],
            capsize=1.5,
            error_kw={"elinewidth": 0.8}
        )
        if category_idx == 0:
            bars3.append(bar[0])
            bars3.append(bar_[0])
ax3.set_xlim((-bar_width / 2, bar_width * n_groups - bar_width / 2))
ax3.set_ylim((6, 15))
ax3.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax3.invert_yaxis()
ax3.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
ax3.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.1f'))
ax3.set_xticks(index + bar_width * (n_groups - 1) / 2, ['TTG ($\\downarrow$)'])
ax3.grid(axis='y', linestyle='--', alpha=0.7, linewidth=0.5)
ax3.set_ylabel('[s]', rotation=0)
ax3.yaxis.set_label_coords(-0.2, 1.02)


categories = ['col. rate']
means = np.array(data_means)[:, 4:5]
std_dev = np.array(data_std_dev)[:, 4:5]
means_ = np.array(data_means)[:, 5:6]
std_dev_ = np.array(data_std_dev)[:, 5:6]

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
        bar_ = ax4.bar(
            index[category_idx] + group_idx * bar_width,
            means_[group_idx][category_idx],
            bar_width - 0.01,
            bottom=means[group_idx][category_idx],
            edgecolor=colors[group_idx],  # Outline color
            facecolor='none',              # Hollow (transparent) fill
            linewidth=0.7,                # Outline thickness
            # yerr=std_dev_[group_idx][category_idx],
            capsize=1.5,
            error_kw={"elinewidth": 0.8}
        )
        if category_idx == 0:
            bars4.append(bar[0])
            bars4.append(bar_[0])
ax4.set_xlim((-bar_width / 2, bar_width * n_groups - bar_width / 2))
ax4.set_yscale('log')
ax4.set_ylim((0, 30.))
ax4.set_yticks([0.001, 0.04, 3, 14, 25])
ax4.set_yticklabels(['0', '0.04', '3', '14', '25'])
# ax4.get_yaxis().set_major_formatter(
#     lambda x, _: '0' if x == 0 else f'{int(x)}' if x == int(x) else f'{x:.1f}'
# )
ax4.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax4.set_ylim((0, 8.4))
# ax4.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax4.invert_yaxis()
# ax4.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
# ax4.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.1f'))
ax4.set_xticks(index + bar_width * (n_groups - 1) / 2, ['col. rate ($\\downarrow$)'])
ax4.grid(axis='y', linestyle='--', alpha=0.7, linewidth=0.5)
ax4.set_ylabel('%', rotation=0)
ax4.yaxis.set_label_coords(-0.2, 1.02)


categories = ['col. speed']
means = np.array(data_means)[:, 6:7]
std_dev = np.array(data_std_dev)[:, 6:7]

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
ax5.set_ylim((0.0, 1.2))
ax5.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax5.invert_yaxis()
ax5.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
ax5.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.1f'))
ax5.set_xticks(
    index + bar_width * (n_groups - 1) / 2,
    ['$\\vert\\vert\\dot{p}-\\dot{p}_c\\vert\\vert$ ($\\downarrow$)']
)
ax5.grid(axis='y', linestyle='--', alpha=0.7, linewidth=0.5)
ax5.set_ylabel('[m/s]', rotation=0)
ax5.yaxis.set_label_coords(-0.2, 1.02)


# categories = ['col. agent speed']
# means = np.array(data_means)[:2, 5:6]
# std_dev = np.array(data_std_dev)[:2, 5:6]


# group_names = ['SAC', 'ProDMP']
# colors = ['#50b07b', '#dd7c99']

# n_categories = len(categories)
# n_groups = len(group_names)
# index = np.arange(n_categories)

# ax6 = plt.subplot(gs[5])
# bars6 = []
# for group_idx in range(n_groups):
#     # Loop over categories
#     for category_idx in range(n_categories):
#         bar = ax6.bar(
#             index[category_idx] + group_idx * bar_width,
#             means[group_idx][category_idx],
#             bar_width,
#             color=colors[group_idx],
#             yerr=std_dev[group_idx][category_idx],
#             capsize=1.5,
#             error_kw={"elinewidth": 0.8},
#             label=group_names[group_idx] if category_idx == 0 else ""
#         )
#         if category_idx == 0:
#             bars6.append(bar[0])
# ax6.set_xlim((-bar_width / 2, bar_width * n_groups - bar_width / 2))
# ax6.set_ylim((0, 1.1))
# ax6.tick_params(axis='y', which='both', labelsize=6, pad=0)
# # ax6.invert_yaxis()
# ax6.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
# ax6.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.1f'))
# ax6.set_xticks(
#     index + bar_width * (n_groups - 1) / 2,
#     ['$\\vert\\vert\\dot{p}\\vert\\vert$ ($\\downarrow$)']
# )
# ax6.grid(axis='y', linestyle='--', alpha=0.7, linewidth=0.5)
# ax6.set_ylabel('[m/s]', rotation=0)
# ax6.yaxis.set_label_coords(-0.2, 1.02)


categories = ['braking']
means = np.array(data_means)[2:, 8:9]
std_dev = np.array(data_std_dev)[2:, 8:9]

group_names = [
    'MPC-HS-uncert', 'MPC-HS-relax', "ProDMP-MPC-HS-Prox-Relax",
    "ProDMP-MPC-HS-Prox-Relax-GCA"
]
colors = ['#618FCF', '#719fff', '#ecbe7b', '#DB804E', '#BB602E']
n_categories = len(categories)
n_groups = len(group_names)
index = np.arange(n_categories)

ax7 = plt.subplot(gs[5])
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
ax7.set_ylim((0, 250))
ax7.set_yticks([0.01, 20, 100, 200])
# ax7.get_yaxis().set_major_formatter(ticker.ScalarFormatter())
ax7.get_yaxis().set_major_formatter(
    lambda x, _: '0' if x == 0 else f'{int(x)}' if x == int(x) else f'{x:.1f}'
)
ax7.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax7.invert_yaxis()
# ax7.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
ax7.set_xticks(index + bar_width * (n_groups - 1) / 2, ['braking ($\\downarrow$)'])
ax7.grid(axis='y', linestyle='--', alpha=0.7, linewidth=0.5)
ax7.set_ylabel('%', rotation=0)
ax7.yaxis.set_label_coords(-0.2, 1.02)


legend_ax = plt.subplot(gs[1, :])
legend_ax.axis('off')  # Hide axes
group_names = [
    'GA3C-CADRL', 'ProDMP-Prox', 'MPC-HS-uncert', 'MPC-HS-relax', "ProDMP-MPC-HS-Prox-Relax",
    "ProDMP-MPC-HS-Prox-Relax-GCA"
]
# Combine all bar objects and create single legend
all_bars = bars1 + bars2 + bars3 + bars4 + bars5 + bars7
legend_ax.legend(
    handles=all_bars,
    labels=group_names,
    loc='upper center',
    ncol=3,
    bbox_to_anchor=(0.5, 0.),
    frameon=False,
    # handletextpad=0.5,
    columnspacing=0.2,
    fontsize=8,
)

# Customize the plot
# plt.title('Performance')
# plt.xlabel('Categories')

# Show the plot
if len(sys.argv) > 1 and "pgf" == sys.argv[1]:
    plt.savefig('temp.pgf', bbox_inches='tight')
else:
    plt.show()

