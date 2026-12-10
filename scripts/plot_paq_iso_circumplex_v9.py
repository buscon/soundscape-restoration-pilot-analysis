"""ISO circumplex of the PAQ ratings of the seven participants (individual ratings and means).

Input: data/paq_ratings_20261124_155813.csv (web-tool export, first rating only) and the
participant mapping in data/consolidated_data_v5.csv. Output: results/figures/paq_iso_circumplex_v9.png
"""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import Circle
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'data'
FIGURES = ROOT / 'results' / 'figures'

V5 = DATA / 'consolidated_data_v5.csv'
raw = pd.read_csv(DATA / 'paq_ratings_20261124_155813.csv', encoding='utf-8-sig')
raw = raw[raw['is_repeat'] == 0].copy()
raw['soundscape_id'] = raw['filename'].str[:2].astype(int)
mp = pd.read_csv(V5)[['participant_id', 'participant_num']].drop_duplicates()
df = raw.merge(mp, on='participant_id', validate='many_to_one')
assert len(df) == 21 and df['participant_num'].nunique() == 7

COL = {1: '#2ecc71', 2: '#3498db', 3: '#e74c3c'}
NAME = {1: 'S1 Natural', 2: 'S2 Mixed', 3: 'S3 Urban'}

fig, ax = plt.subplots(figsize=(8, 8))
ax.add_patch(Circle((0, 0), 1, fill=False, color='gray', linestyle='--', alpha=0.4, linewidth=1))
ax.axhline(0, color='gray', linewidth=0.8, alpha=0.6)
ax.axvline(0, color='gray', linewidth=0.8, alpha=0.6)
ax.set_xlim(-1.3, 1.3); ax.set_ylim(-1.3, 1.3); ax.set_aspect('equal')
ax.set_xlabel('ISOPleasantness'); ax.set_ylabel('ISOEventfulness')
ax.grid(True, alpha=0.15)
for lab, (x, y) in {'Pleasant': (1.12, 0), 'Annoying': (-1.12, 0), 'Eventful': (0, 1.18),
                    'Uneventful': (0, -1.18)}.items():
    ax.text(x, y, lab, ha='center', va='center', fontsize=9, color='gray')

for sid in (1, 2, 3):
    d = df[df['soundscape_id'] == sid]
    ax.scatter(d['iso_pleasant'], d['iso_eventful'], c=COL[sid], s=70, alpha=0.55, edgecolors='none', zorder=2)
    # one label per position (participants with identical ratings share a label)
    for (x, y), g in d.groupby([d['iso_pleasant'].round(3), d['iso_eventful'].round(3)]):
        label = ', '.join('P%d' % n for n in sorted(g['participant_num']))
        ax.annotate(label, (x, y), textcoords='offset points', xytext=(6, 5), fontsize=7,
                    color='dimgray', zorder=6,
                    bbox=dict(boxstyle='round,pad=0.1', facecolor='white', edgecolor='none', alpha=0.7))
    mx, my = d['iso_pleasant'].mean(), d['iso_eventful'].mean()
    ax.scatter(mx, my, c=COL[sid], s=220, marker='o', edgecolors='black', linewidth=1.8, zorder=4)
    print('S%d mean ISOPleasantness %+.3f, ISOEventfulness %+.3f (n=%d)' % (sid, mx, my, len(d)))

handles = [Line2D([], [], marker='o', linestyle='', color=COL[s], alpha=0.6, markersize=8,
                  label='%s, individual ratings' % NAME[s]) for s in (1, 2, 3)]
handles += [Line2D([], [], marker='o', linestyle='', markerfacecolor='lightgray', markeredgecolor='black',
                   markersize=11, label='Mean per soundscape')]
ax.legend(handles=handles, loc='lower left', fontsize=8, framealpha=0.95)
plt.tight_layout()
plt.savefig(FIGURES / 'paq_iso_circumplex_v9.png', dpi=300, bbox_inches='tight')
print('Saved: paq_iso_circumplex_v9.png')
