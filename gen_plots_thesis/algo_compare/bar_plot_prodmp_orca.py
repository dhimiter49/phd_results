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
    'SAC', 'ProDMP', 'MPC-HS-Uncert', 'MPC-HS-Relax', "ProDMP-MPC-HS", "ProDMP-MPC-HS-DA",
    "ProDMP-MPC-HS-Prox-Relax"
]
colors = ['#50b07b', '#dd7c99', '#618FCF', '#719fff', '#ecbe7b', '#DB804E', '#BB602E']

# Values for each group
data_means = [
    [3.4791570199999997, 6.445729843528812, 9.709772756438323, 52.02, 8.46, 2.8, 1.6426446678183158, 0.9195763418313332, 0.019351897290846232, 3.848, 0.016989731148270414, 0, 22786.4],
    [6.5850144844, 7.591177836004552, 8.46041019760001, 74.62, 13.64, 4.180000000000001, 1.3538610440964391, 0.9646392895605629, 0.011474908807366435, 2.28, 0.010473869894813453, 0.0, 1795.6],

    [1.3926620166200923, 7.5898778359511345, 10.327, 57.3, 0.0, 16.1, 1.2415945636026016, 0.0, 0.0015409447635179605, 0.31, 0.0012584237186422092, 751.4, 8876.0],
    [4.535094290580322, 7.807160493827162, 8.928008088978768, 81.0, 1.1, 6.4, 1.2308930929209547, 0.19166199919658344, 0.0048742871248391795, 0.97, 0.004553105553340358, 196.6, 3389.0],

    [5.676061949199999, 8.304278124875783, 10.301389438808291, 62.2, 4.1, 1.5400000000000003, 1.0777115573690879, 0.888779812431532, 0.013722070288759852, 2.73, 0.009561890901890241, 4.859999999999999, 12403.2],
    [5.7997811401999995, 8.355603976440722, 10.355760318136692, 62.0, 3.8200000000000003, 1.08, 1.0675471051588024, 0.9060251264742257, 0.011274893398715785, 2.244, 0.008999331670782382, 4.4799999999999995, 12756.0],
    [5.451944362333333, 8.107545069776338, 9.073130240112675, 82.46666666666667, 1.3666666666666665, 0.8666666666666667, 1.259233260370308, 0.7412328914989668, 0.021514747385725966, 4.28, 0.011985833780475746, 6.5, 4868.0]
 ]
# Standard deviations (set to None or 0 to remove error bars)
data_std_dev = [
    [0.3265324168368256, 0.06635549445124198, 0.1426168362804593, 1.7715529910222838, 1.3965672200076877, 0.48744230427815777, 0.03536016785788578, 0.009958226055188476, 0.0013913398568252242, 0.27688264662127166, 0.0013069854862156846, 0, 1421.1014601357638],
    [0.2382972246967812, 0.11007440769528101, 0.16262068213914124, 0.541848687365761, 1.2483589227461787, 1.026450193628507, 0.05479525961716572, 0.010465776929142075, 0.0006273871485035409, 0.12585706178041825, 0.0004581582874750191, 0.0, 870.4972372156043],
    [None, None, None, None, None, None, None, None, None, None, None, None, None],
    [None, None, None, None, None, None, None, None, None, None, None, None, None],
    [0.258740539800452, 0.1424578990932487, 0.25559759470730575, 2.6321094202179363, 1.129601699715435, 0.1854723699099141, 0.06982007196625263, 0.013994236054556922, 0.003555785060395941, 0.7064842531861555, 0.0020614463823059566, 1.3676256797823008, 1538.1452987283094],
    [0.27547414093750267, 0.1718019412640484, 0.2653099221557321, 2.4058262613912915, 1.0186265262597474, 0.4707440918375928, 0.053631197554555296, 0.015852489197840915, 0.0010623518978933946, 0.21058015101143793, 0.0009296695834271131, 1.0476640682967036, 1700.345376680867],
    [0.13468730055045358, 0.0201994579978367, 0.10107980993531575, 1.4704496666741826, 0.047140452079103105, 0.2054804667656326, 0.07400635908214429, 0.051338376936565115, 0.013573920448605392, 2.701160244536904, 0.006074483197937207, 0.5354126134736337, 768.081158906184]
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
ax1.set_ylim((50, 85))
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
ax2.set_ylim((0, 7))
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
ax3.set_ylim((5, 12))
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
ax4.set_ylim((0, 22.))
ax4.set_yticks([0.01, 1., 2., 4., 8, 15, 20])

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
ax7.set_ylim((0, 10))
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
    'MPC-HS-Uncert', 'MPC-HS-AD', "ProDMP-MPC-HS", "ProDMP-MPC-HS-AD",
    "ProDMP-MPC-HS-Prox-Relax"
]
colors = ['#618FCF', '#719fff', '#ecbe7b', '#DB804E', '#BB602E']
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
ax8.set_ylim((0, 800))
ax8.set_yticks([5, 100, 400, 750])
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
    'SAC', 'ProDMP', 'MPC-HS-Uncert', 'MPC-HS-Relax', "ProDMP-MPC-HS", "ProDMP-MPC-HS-DA",
    "ProDMP-MPC-HS-Prox-Relax"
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

