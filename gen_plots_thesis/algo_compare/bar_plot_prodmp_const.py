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

fig = plt.figure(figsize=(6, 1.6))
gs = gridspec.GridSpec(
    2, 7, height_ratios=[8, 1], width_ratios=[1, 1, 1, 1, 1, 1, 0.7],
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
    'SAC', 'ProDMP', 'MPC-10', 'MPC-20', "MPC-SH-20", "ProDMP-MPC", "ProDMP-MPC-SH"
]
colors = ['#50b07b', '#dd7c99', '#618FCF', '#719fff', '#88c0d0', '#ecbe7b', '#DB804E']

# Values for each group
data_means = [
    [7.871548540000001, 7.332397391486086, 7.440859943703833, 89.24, 6.959999999999999, 2.24, 1.7332495623399886, 0.8975497430729618, 0.11486543931210122, 22.854, 0.16263926033615989, 0, 1729.6],
    [10.055643306799999, 7.201848346749209, 7.259576518825499, 94.48000000000002, 3.5199999999999996, 1.12, 1.2973408246869407, 0.8870451389798404, 0.1060524625712369, 21.098000000000003, 0.09235763243658432, 0.0, 2060.8],
    [8.170434009693208, 6.277860962566845, 6.5198, 93.5, 0.0, 2.0, 1.1963707865780469, 0.0, 0.3031951684860402, 60.32, 0.34809552734727567, 19.0, 331.0],
    [8.64673436096849, 6.287343096234309, 6.450699999999999, 95.6, 0.0, 0.8, 1.2697472256446305, 0.0, 0.28969454853873833, 57.63, 0.32419003946372416, 16.9, 236.0],
    [8.715682099339048, 6.286354166666667, 6.434900000000001, 96.0, 0.0, 0.2, 1.3837626391236455, 0.0, 0.2919449079381656, 58.08, 0.3219659845144017, 0.7, 245.0],
    [9.614787976599999, 6.661081452187832, 6.67912, 99.46, 0.0, 0.5399999999999999, 1.3086888605151699, 0.0, 0.2494243357384493, 49.620000000000005, 0.2804583356691538, 0.86, 381.6],
    [9.699966228200001, 6.556695095023423, 6.566340000000001, 99.72, 0.0, 0.26000000000000006, 1.3311538913211896, 0.0, 0.24635368437881153, 49.01, 0.2557231364188278, 0.26000000000000006, 326.0]
 ]
# Standard deviations (set to None or 0 to remove error bars)
data_std_dev = [
    [0.2001033550173169, 0.0894484362059138, 0.10211057422651326, 1.024890238025513, 0.5986651818838304, 4.127953488110059, 0.03237762715965427, 0.011952438281576052, 0.02272292668420115, 4.520126546901094, 0.033336304061750234, 0, 466.6397325560694],
    [0.22089668004599558, 0.08083533226638402, 0.08757515411389197, 0.7833262411026453, 0.8518215775618742, 0.2315167380558045, 0.07711395032237946, 0.0297687263409891, 0.008016645736738699, 1.5950222568980033, 0.007926827428057953, 0.0, 288.3528394172667],
    [None, None, None, None, None, None, None, None, None, None, None, None, None],
    [None, None, None, None, None, None, None, None, None, None, None, None, None],
    [None, None, None, None, None, None, None, None, None, None, None, None, None],
    [0.09699098258228848, 0.020260929705720108, 0.019247794678871798, 0.13564659966250603, 0.0, 0.13564659966250536, 0.029801343727113468, 0.0, 0.056677799538093376, 11.275456531777328, 0.06411134822018481, 0.14966629547095767, 28.146758250285234],
    [0.054365361932499856, 0.008610856431193891, 0.007437902930262217, 0.07483314773547914, 0.0, 0.10198039027185571, 0.05093880123953489, 0.0, 0.07388874253043465, 14.699038063764581, 0.07562067337915715, 0.10198039027185571, 11.593101396951552]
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
ax1.set_ylim((85, 100))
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
ax2.set_ylim((7, 10.6))
ax2.tick_params(axis='y', which='both', labelsize=6, pad=2)
ax2.yaxis.set_major_locator(ticker.MaxNLocator(integer=True))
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
ax3.set_ylim((6.1, 7.5))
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
ax4.set_ylim((0, 14.))
ax4.set_yticks([0.01, 0.1, 0.2, 0.5, 1, 4, 8])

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
ax5.set_ylim((1.0, 1.8))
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


categories = ['col. area']
means = np.array(data_means)[:, 9:10]
std_dev = np.array(data_std_dev)[:, 9:10]

group_names = [
    'SAC', 'ProDMP', 'MPC-10', 'MPC-20', "MPC-SH-20", "ProDMP-MPC", "ProDMP-MPC-SH"
]
colors = ['#50b07b', '#dd7c99', '#618FCF', '#719fff', '#88c0d0', '#ecbe7b', '#DB804E']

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
ax7.set_ylim((10, 90))
ax7.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax7.invert_yaxis()
ax7.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
ax7.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.0f'))
ax7.set_xticks(index + bar_width * (n_groups - 1) / 2, ['col. area ($\\downarrow$)'])
ax7.grid(axis='y', linestyle='--', alpha=0.7, linewidth=0.5)
ax7.set_ylabel('%', rotation=0)
ax7.yaxis.set_label_coords(-0.2, 1.02)


categories = ['braking']
means = np.array(data_means)[2:, 11:12]
std_dev = np.array(data_std_dev)[2:, 11:12]

group_names = [
    'MPC-10', 'MPC-20', "MPC-SH-20", "ProDMP-MPC", "ProDMP-MPC-SH"
]
colors = ['#618FCF', '#719fff', '#88c0d0', '#ecbe7b', '#DB804E']
n_categories = len(categories)
n_groups = len(group_names)
index = np.arange(n_categories)

ax8 = plt.subplot(gs[6])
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
ax8.set_ylim((0, 25))
ax8.set_yticks([0.5, 1, 6, 10, 20])
# ax8.get_yaxis().set_major_formatter(ticker.ScalarFormatter())
ax8.get_yaxis().set_major_formatter(
    lambda x, _: '0' if x == 0 else f'{int(x)}' if x == int(x) else f'{x:.1f}'
)
ax8.tick_params(axis='y', which='both', labelsize=6, pad=0)
# ax8.invert_yaxis()
# ax8.yaxis.set_major_locator(ticker.MaxNLocator(nbins='auto'))
ax8.set_xticks(index + bar_width * (n_groups - 1) / 2, ['braking ($\\downarrow$)'])
ax8.grid(axis='y', linestyle='--', alpha=0.7, linewidth=0.5)
ax8.set_ylabel('%', rotation=0)
ax8.yaxis.set_label_coords(-0.2, 1.02)


legend_ax = plt.subplot(gs[1, :])
legend_ax.axis('off')  # Hide axes
group_names = [
    'SAC', 'ProDMP', 'MPC-10', 'MPC-20', "MPC-SH-20", "ProDMP-MPC", "ProDMP-MPC-SH"
]
# Combine all bar objects and create single legend
all_bars = bars1 + bars2 + bars3 + bars4 + bars5 + bars7
legend_ax.legend(
    handles=all_bars,
    labels=group_names,
    loc='upper center',
    ncol=4,  # One column per group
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

