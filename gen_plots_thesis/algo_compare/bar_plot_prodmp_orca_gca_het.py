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
    2, 6, height_ratios=[8, 1], width_ratios=[1, 1, 1, 1, 1, 0.55],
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
    'ORCA', 'GA3C-CADRL', "ProDMP-Prox", 'MPC-HS-uncert', "ProDMP-MPC-HS-Prox-Relax",
    "ProDMP-MPC-HS-Prox-Relax-GCA"
]
colors = ['#999999', '#50b07b', '#dd7c99', '#618FCF', '#ecbe7b', '#DB804E']

# Values for each group
# return, ttg, ttg_w_to, success, col_not_passive, col_passive, col speed, col agent speed, braking
data_means = [
    [-0.519564737638283, 8.413066666666653, 8.70673702087283, 97.39999999999999, 1.0, 0.6, 0.762361047402182, 0.43111509671286935, 0.0],
    [0.3956217822375961, 7.87653333333332, 8.121555487334286, 97.93333333333334, 1.9333333333333333, 0.13333333333333333, 0.8115374110134582, 0.8055555555555555, 0.0],

    [0.3343047976777793, 10.822066666666652, 12.16667557116798, 82.66666666666667, 8.600000000000001, 0.0, 0.8864565540330299, 0.926510341889291, 0.0],
    [0.2705303724648575, 10.084466666666652, 10.799560569801406, 92.2, 0., 2.166666666667, 0.9332023996573229, 0.0, 198.66666666666666],

    [0.5151978080454785, 10.570333333333316, 11.151530626192995, 93.39999999999999, 0.0, 0.6, 0.873705632156796, 0.0, 45.46666666666667],
    [0.14666037555412112, 11.253266666666649, 11.897084215796, 91.60000000000001, 0.06666666666666667, 0.4000000000000001, 0.9952726396105533, 0.11108721284553529, 31.866666666666664],
 ]
# Standard deviations (set to None or 0 to remove error bars)
data_std_dev = [
    [0.15950653457575217, 0.07260529518491636, 0.011171308036210015, 0.5656854249492393, 0.282842712474619, 0.43204937989385733, 0.039829256227441684, 0.07942658166131103, 0.0],
    [0.06259380268086218, 0.04446191878700494, 0.07337139890122259, 0.7363574011458162, 0.7363574011458174, 0.09428090415820634, 0.08455819658431603, 0.0671280331866365, 0.0],
    [0.05462099734635431, 0.493029446945673, 0.5748528773394467, 2.4513035081133587, 1.3952299690970897, 0.0, 0.015087210190065883, 0.041906363677326516, 0.0],
    [0.02434085354392422, 0.17435858325747938, 0.24982880212996747, 1.0198039027185604,  0.0, 0.24944382578492946, 0.033805722311021934, None, 9.94026603712842],
    [0.053314872941328716, 0.2009184466947295, 0.26574042627262534, 1.2754084313139242, 0.0, 0.43204937989385733, 0.11052417688398712, None, 2.041785710815141],
    [0.2502720286403274, 0.8143838952784429, 1.0018649398038686, 3.680579664491265, 0.09428090415820635, 5.551115123125783e-17, 0.006634865860109461, 0.1571010430123827, 8.696870446060213]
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
ax1.set_ylim((80, 100))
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
ax2.set_ylim((-0.8, 0.8))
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
ax3.set_ylim((6, 13))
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
ax4.set_ylim((0, 15.))
ax4.set_yticks([0.001, 0.6, 2, 3.5,  10])
ax4.set_yticklabels(['0', '0.6', '2', '3.5', '10'])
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
ax5.set_ylim((0.6, 1.1))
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
means = np.array(data_means)[3:, 8:9]
std_dev = np.array(data_std_dev)[3:, 8:9]

group_names = [
    'MPC-HS-uncert', "ProDMP-MPC-HS-Prox-Relax", "ProDMP-MPC-HS-Prox-Relax-GCA"
]
colors = ['#618FCF', '#ecbe7b', '#DB804E']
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
ax7.set_ylim((0, 220))
ax7.set_yticks([10, 50, 200])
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
    'ORCA', 'GA3C-CADRL', "ProDMP-Prox", 'MPC-HS-uncert', "ProDMP-MPC-HS-Prox-Relax",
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

