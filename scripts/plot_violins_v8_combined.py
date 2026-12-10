"""Violin plots v8: Combined June + November data with correct N labels.

Data: 7 participants (P1-P4 from June; P5-P7 from November)
PRSS/ROS: n=7 per soundscape
PAQ: n=7 per soundscape (all participants)

FIXES:
1. Fascination = prss1 (not (prss1+prss5)/2)
2. Compatibility = (prss3 + prss5) / 2 (not just prss3)
3. Relaxation = (ros1 + ros3 + ros6) / 3 (Appendix A)
4. Clearing = (ros4 + ros5) / 2 (Appendix A)
5. PRSS/ROS totals (not plotted here) = item means, as in Uebel et al. (2021)
6. Plot titles show ACTUAL N (not "N=7" for PRSS/ROS!)
"""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import Patch

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'data'
TABLES = ROOT / 'results' / 'tables'
FIGURES = ROOT / 'results' / 'figures'

# Load combined PRSS/ROS data (n=7)
df_prss_ros = pd.read_csv(TABLES / 'prss_ros_combined_v8.csv')
df_prss_ros['soundscape_str'] = df_prss_ros['soundscape_id'].astype(str)

# Load PAQ data (n=7) from consolidated v5
df_paq = pd.read_csv(DATA / 'consolidated_data_v5.csv')
df_paq['soundscape_str'] = df_paq['soundscape_id'].astype(str)

# Colors
SOUNDSCAPE_COLORS = {'1': '#2ecc71', '2': '#3498db', '3': '#e74c3c'}
SOUNDSCAPE_NAMES = {'1': 'S1 Natural', '2': 'S2 Mixed', '3': 'S3 Urban'}
PARTICIPANT_COLORS = {1: '#e41a1c', 2: '#377eb8', 3: '#4daf4a', 4: '#984ea3', 5: '#ff7f00', 6: '#9932CC', 7: '#FFD700'}
ORDER = ['1', '2', '3']


def make_violin_plot_prss_ros(subscales_dict, title, filename, ylim, ylabel, n_per_soundscape):
    """Violin plots for PRSS/ROS with correct N label."""
    n = len(subscales_dict)
    ncols = 2 if n > 3 else n
    nrows = (n + ncols - 1) // ncols
    fig, axes = plt.subplots(nrows, ncols, figsize=(7 * ncols, 5 * nrows))
    axes = [axes] if n == 1 else axes.flatten()
    fig.suptitle(title, fontsize=14, y=1.02)

    for ax, (col, label) in zip(axes, subscales_dict.items()):
        plot_df = df_prss_ros.dropna(subset=[col]).copy()
        actual_n = plot_df.groupby('soundscape_str').size()

        # Colored violins
        sns.violinplot(data=plot_df, x='soundscape_str', y=col, hue='soundscape_str',
                       ax=ax, inner=None, palette=SOUNDSCAPE_COLORS, alpha=0.4,
                       order=ORDER, legend=False)

        # Participant points
        sns.stripplot(data=plot_df, x='soundscape_str', y=col, hue='participant_num',
                      ax=ax, jitter=0.1, size=8, alpha=0.9,
                      palette=PARTICIPANT_COLORS, dodge=False,
                      order=ORDER, legend=False)

        ax.set_title(label, fontsize=12)
        ax.set_xlabel('')
        ax.set_xticks(range(3))
        ax.set_xticklabels([SOUNDSCAPE_NAMES[s] for s in ORDER], fontsize=9)
        ax.set_ylabel(ylabel)
        ax.set_ylim(ylim)
        if ylim[0] < 0:
            ax.axhline(0, color='black', linestyle='--', alpha=0.4, linewidth=0.8)

        # Add N annotation
        n_text = f"n={actual_n.get('1', 0)}, {actual_n.get('2', 0)}, {actual_n.get('3', 0)}"
        ax.annotate(n_text, xy=(0.5, 0.98), xycoords='axes fraction',
                    ha='center', va='top', fontsize=9, fontweight='bold',
                    bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))

        # Legend OUTSIDE
        ss_handles = [Patch(facecolor=SOUNDSCAPE_COLORS[s], alpha=0.5, edgecolor='gray',
                            label=f"{SOUNDSCAPE_NAMES[s]}") for s in ORDER]
        p_handles = [Patch(facecolor=PARTICIPANT_COLORS[p], label=f'P{p}')
                     for p in sorted(plot_df['participant_num'].unique())]
        ax.legend(handles=ss_handles + p_handles,
                  loc='center left', bbox_to_anchor=(1.02, 0.5),
                  fontsize=7, title='Legend', title_fontsize=8, framealpha=0.95)

    for ax in axes[n:]:
        ax.set_visible(False)

    plt.tight_layout()
    plt.savefig(FIGURES / filename, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved: {filename}")


def make_violin_plot_paq(subscales_dict, title, filename, ylim, ylabel):
    """Violin plots for PAQ (n=7)."""
    n = len(subscales_dict)
    ncols = 2 if n > 3 else n
    nrows = (n + ncols - 1) // ncols
    fig, axes = plt.subplots(nrows, ncols, figsize=(7 * ncols, 5 * nrows))
    axes = [axes] if n == 1 else axes.flatten()
    fig.suptitle(title, fontsize=14, y=1.02)

    for ax, (col, label) in zip(axes, subscales_dict.items()):
        plot_df = df_paq.dropna(subset=[col]).copy()

        sns.violinplot(data=plot_df, x='soundscape_str', y=col, hue='soundscape_str',
                       ax=ax, inner=None, palette=SOUNDSCAPE_COLORS, alpha=0.4,
                       order=ORDER, legend=False)

        sns.stripplot(data=plot_df, x='soundscape_str', y=col, hue='participant_num',
                      ax=ax, jitter=0.1, size=8, alpha=0.9,
                      palette=PARTICIPANT_COLORS, dodge=False,
                      order=ORDER, legend=False)

        ax.set_title(label, fontsize=12)
        ax.set_xlabel('')
        ax.set_xticks(range(3))
        ax.set_xticklabels([SOUNDSCAPE_NAMES[s] for s in ORDER], fontsize=9)
        ax.set_ylabel(ylabel)
        ax.set_ylim(ylim)

        # Legend OUTSIDE
        ss_handles = [Patch(facecolor=SOUNDSCAPE_COLORS[s], alpha=0.5, edgecolor='gray',
                            label=SOUNDSCAPE_NAMES[s]) for s in ORDER]
        p_handles = [Patch(facecolor=PARTICIPANT_COLORS[p], label=f'P{p}')
                     for p in sorted(plot_df['participant_num'].unique())]
        ax.legend(handles=ss_handles + p_handles,
                  loc='center left', bbox_to_anchor=(1.02, 0.5),
                  fontsize=7, title='Legend', title_fontsize=8, framealpha=0.95)

    for ax in axes[n:]:
        ax.set_visible(False)

    plt.tight_layout()
    plt.savefig(FIGURES / filename, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved: {filename}")


if __name__ == '__main__':
    # PRSS plot (n=7)
    make_violin_plot_prss_ros(
        {'prss_fascination': 'Fascination', 'prss_being_away': 'Being Away',
         'prss_compatibility': 'Compatibility', 'prss_extent': 'Extent'},
        'PRSS-SF Subscales (Combined June+November, N=7 participants)\nv8: Fascination=prss1, Compatibility=(prss3+prss5)/2',
        'prss_violin_v8.png', (-3.5, 3.5), 'Score (-3 to +3)', n_per_soundscape=7)

    # ROS plot (n=7)
    make_violin_plot_prss_ros(
        {'ros_relaxation_calmness': 'Relaxation & Calmness',
         'ros_attention_restoration': 'Attention Restoration',
         'ros_clearing_thoughts': "Clearing One's Thoughts"},
        'ROS Subscales (Combined June+November, N=7 participants)\nv8: Relaxation=(ros1+ros3+ros6)/3, Clearing=(ros4+ros5)/2',
        'ros_violin_v8.png', (-3.5, 3.5), 'Score (-3 to +3)', n_per_soundscape=7)

    # PAQ plot (n=7)
    make_violin_plot_paq(
        {'pleasant': 'Pleasant', 'vibrant': 'Vibrant', 'eventful': 'Eventful',
         'chaotic': 'Chaotic', 'annoying': 'Annoying', 'monotonous': 'Monotonous',
         'uneventful': 'Uneventful', 'calm': 'Calm'},
        'PAQ Items (N=7 participants)',
        'paq_violin_v8.png', (0.5, 5.5), 'Rating (1-5)')
    
    print("\nAll violin plots regenerated (v8: Combined June+November, correct N).")
