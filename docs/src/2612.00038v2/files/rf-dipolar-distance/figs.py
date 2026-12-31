"""図1（spec_*.csv）・図2（os_*.txt の値）。# no-test"""
import numpy as np, re, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#cccccc', 'xtick.color': '#666666', 'ytick.color': '#666666', 'axes.labelcolor': '#666666', 'text.color': '#191919'})
C, Dc, G = '#257de0', '#f47230', '#666666'
f, ax = plt.subplots(figsize=(7.2, 4), dpi=200)
ax.axvspan(92.9, 102.9, color='#e6e6e6', lw=0); ax.text(97.9, 1.2e-1, 'window', ha='center', color=G)
for n, c, l, z in (('C', C, 'FAD–TrpC, 1.76 nm', 3), ('D', Dc, 'FAD–TrpD, 2.13 nm', 3), ('zero', '#9c9c9c', 'no coupling', 2)):
    a = np.loadtxt(f'figs/spec_{n}.csv', delimiter=','); y = np.where(a[:, 2] > 1e-9, a[:, 2], np.nan); ax.step(a[:, 0], y, where='post', color=c, lw=2, label=l, zorder=z)
ax.axvline(80.9, color=G, lw=1.5, ls=(0, (6, 4)), zorder=1); ax.text(80, 1.3e-6, 'span of FAD•−,\n80.9 MHz', ha='right', color=G)
ax.set(yscale='log', ylim=(1e-6, 2e-1), xlim=(0, 165), xlabel='frequency (MHz)', ylabel='strength per state per MHz'); ax.grid(axis='y', color='#ececec', lw=.8); ax.set_axisbelow(True); ax.legend(frameon=False, loc='lower left')
f.tight_layout(); f.savefig('figs/fig1_spectrum.png'); plt.close(f)
rows = {}
for l in open('os_nat1.txt').readlines() + open('os_nat2.txt').readlines() + open('os_lab.txt').readlines():
    m = re.match(r'(\w+) (FAD\d·Trp\d) N=\d+ 端 [\d.]+ Δ=(\d+): C 最小/平均/最大 (\S+) (\S+) (\S+) .*? D (\S+) (\S+) (\S+) ', l); rows[(m[1], m[2], m[3])] = [float(x) for x in m.groups()[3:]]
show = [(('nat', 'FAD5·Trp4', '12'), 'natural FAD5·Trp4\nedge+12 to +22 MHz'), (('nat', 'FAD4·Trp3', '12'), 'natural FAD4·Trp3\nedge+12 to +22 MHz'), (('lab', 'FAD4·Trp3', '12'), '²H+¹⁵N FAD4·Trp3\nedge+12 to +22 MHz'), (('lab', 'FAD4·Trp3', '23'), '²H+¹⁵N FAD4·Trp3\nedge+23 (≈75–85 MHz)')]
f, ax = plt.subplots(figsize=(7.2, 3.6), dpi=200)
for i, (k, l) in enumerate(show):
    v = rows[k]
    for off, c, s in ((-.16, C, v[:3]), (.16, Dc, v[3:])):
        ax.plot([s[0], s[2]], [i + off] * 2, color=c, lw=5, solid_capstyle='round', label=None if i else ('FAD–TrpC, 1.76 nm' if c == C else 'FAD–TrpD, 2.13 nm')); ax.plot(s[1], i + off, 'o', ms=8, mfc=c, mec='white', mew=2)
ax.set_yticks(range(4), [l for _, l in show]); ax.invert_yaxis(); ax.set(xscale='log', xlabel='strength per state in the window (second order in D)'); ax.set_xticks([2e-4, 5e-4, 1e-3, 2e-3, 5e-3], ['0.0002', '0.0005', '0.001', '0.002', '0.005']); ax.minorticks_off(); ax.grid(axis='x', color='#ececec', lw=.8); ax.set_axisbelow(True); ax.tick_params(length=0); ax.legend(frameon=False, loc='lower center', bbox_to_anchor=(.5, 1), ncol=2)
f.tight_layout(); f.savefig('figs/fig2_orientation.png')
