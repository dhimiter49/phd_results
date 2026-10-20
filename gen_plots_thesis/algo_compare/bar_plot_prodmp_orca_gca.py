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
    'SAC', 'ProDMP', 'MPC-HS-Uncert', 'MPC-HS-Relax', "ProDMP-MPC-HS",
    "ProDMP-MPC-HS-Prox-Relax"
]
colors = ['#50b07b', '#dd7c99', '#618FCF', '#719fff', '#ecbe7b', '#BB602E']

# Values for each group
data_means = [
    [-1.9629322, 6.318539325842695, 12.502409638554218, 17.8, 8.7, 2.3, 1.6214642085242637, 0.9328090775721144, 0.020376618304306843, 4.05, 0.016493192835248128, 0, 43458.0],
    [-4.660701497, 10.164287731855582, 12.713305745984952, 28.560000000000002, 14.219999999999999, 4.16, 1.2228367355412635, 0.9357233928344748, 0.013546172841691604, 2.6959999999999997, 0.010483156515481156, 0.0, 23983.8],

    [-15.411983344631532, 8.338157894736844, 12.277077077077077, 30.4, 0.0, 45.4, 1.1752018472224235, 0.0020842758970033085, 0.005303176998959934, 1.06, 0.003140224307143071, 2403.8, 15926.0],
    [-11.257962053294294, 7.3325, 10.239587852494576, 52.0, 7.8, 34.1, 1.177388843018361, 0.2619928107832438, 0.010464635296870528, 2.08, 0.006814973047180504, 813.4, 5761.0],

    [-6.1918123162, 11.275423456184779, 13.601281696573775, 13.1, 10.319999999999999, 4.06, 1.0064110223092135, 0.88051930480134, 0.01917146970590809, 3.8120000000000003, 0.013725616716321642, 16.26, 35056.2],
    # [5.7997811401999995, 8.355603976440722, 10.355760318136692, 62.0, 3.8200000000000003, 1.08, 1.0675471051588024, 0.9060251264742257, 0.011274893398715785, 2.244, 0.008999331670782382, 4.4799999999999995, 12756.0],
    [-5.544143192, 9.35414942087175, 11.290979243301377, 55.06666666666666, 5.166666666666667, 6.0, 1.1105811259649303, 0.5584687063395299, 0.03034125958771459, 6.036666666666666, 0.019352450843656128, 32.26666666666666, 20977.666666666668]
 ]
# Standard deviations (set to None or 0 to remove error bars)
data_std_dev = [
    [0.15695295494085168, 1.0151200667901312, 0.008226233004639245, 0.08291561975888499, 1.4974979131871937, 0.95, 0.08940883201478099, 0.03046246860340894, 0.0033821283917406793, 0.6726626197433601, 0.0011845266240120271, 0, 1567.362753162139],
    [0.30322753231847394, 0.5535899639657961, 0.2656477798514259, 2.417105707245755, 1.0166612021711068, 1.1603447763488228, 0.05707858250548293, 0.01477417197367797, 0.0011473823365602159, 0.22773669006113176, 0.0006071631184021533, 0.0, 1246.6304023246025],
    [None, None, None, None, None, None, None, None, None, None, None, None, None],
    [None, None, None, None, None, None, None, None, None, None, None, None, None],
    [0.41710836514780975, 0.07377170181043707, 0.18933287193306714, 6.1452420619532955, 1.3673331708109766, 0.5851495535331118, 0.029426186668636195, 0.012294382249885518, 0.002284938465045436, 0.45252182267819957, 0.0015666048108901984, 1.1464728518373213, 1786.4500440818376],
    # [0.27547414093750267, 0.1718019412640484, 0.2653099221557321, 2.4058262613912915, 1.0186265262597474, 0.4707440918375928, 0.053631197554555296, 0.015852489197840915, 0.0010623518978933946, 0.21058015101143793, 0.0009296695834271131, 1.0476640682967036, 1700.345376680867],
    [0.5876135684908306, 0.20248606819246864, 0.3637086100059924, 4.645667037382492, 0.5436502143433366, 0.29439202887759497, 0.04271056891969489, 0.02961531741159099, 0.0046670295880015715, 0.928989893498429, 0.0022331333322359393, 3.030218180630269, 2682.381073267223]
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
ax1.set_ylim((5, 65))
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
ax2.set_ylim((-18, 3))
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
ax3.set_ylim((5, 15))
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
ax4.set_ylim((0, 50.))
ax4.set_yticks([1., 5., 8., 15., 25, 35, 50])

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
ax5.set_ylim((0.5, 1.8))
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
ax7.set_ylim((0, 20))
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
    'MPC-HS-Uncert', 'MPC-HS-AD', "ProDMP-MPC-HS",
    "ProDMP-MPC-HS-AD-Prox"
]
colors = ['#618FCF', '#719fff', '#ecbe7b', '#BB602E']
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
    'SAC', 'ProDMP', 'MPC-HS-Uncert', 'MPC-HS-Relax', "ProDMP-MPC-HS",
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

