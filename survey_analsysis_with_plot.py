import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load the data
df = pd.read_csv('results-survey811155.csv')

# --- Step 1: Identify Columns ---
audiofile_columns = [col for col in df.columns if 'Select the audio file' in col]
prss_ros_columns = [col for col in df.columns if col.startswith('Please rate')]

# --- Step 2: Map Text Responses to Numerical Values ---
response_mapping = {
    '-3 strongly disagree': -3,
    '-2 disagree': -2,
    '-1 somewhat disagree': -1,
    '0 neutral': 0,
    '1 somewhat agree': 1,
    '2 agree': 2,
    '3 strongly agree': 3,
    '-3strongly disagree': -3,
}

for col in prss_ros_columns:
    df[col] = df[col].str.strip().map(response_mapping)

# --- Step 3: Map PRSS/ROS Columns to Subscales ---
prss_mapping = {
    '[The sounds in this recording have fascinating qualities.]': 'Fascination',
    '[The sounds in this recording give me a good break from my day-to-day routine.]': 'Being_Away',
    '[The sounds in this recording seem to fit together quite well]': 'Compatibility',
    '[The sounds in this recording suggest there is much to explore and discover.]': 'Extent',
    '[The sounds in this recording relate to activities I like to do.]': 'Compatibility'
}

# ROS remapped to the three original Korpela et al. (2008) subscales,
# following the adaptation by Uebel et al. (2021):
#   Attention Restoration (1 item)
#   Clearing One's Thoughts (2 items): mental refreshment + thought clarity
#   Relaxation and Calmness (3 items): relaxation + stress recovery + peace
ros_mapping = {
    '[My attention is restored.]':   'Attention_Restoration',
    '[I feel mentally refreshed.]':  'Clearing_Thoughts',
    '[My thoughts are clearer.]':    'Clearing_Thoughts',
    '[I feel relaxed.]':             'Relaxation_Calmness',
    '[I feel less stressed.]':       'Relaxation_Calmness',
    '[I feel a sense of peace.]':    'Relaxation_Calmness',
}

def extract_question_text(column_name):
    start = column_name.find('[')
    end = column_name.find(']')
    return column_name[start:end+1] if start != -1 and end != -1 else column_name

# --- Step 4: Process Each Participant's Responses ---
all_data = []

for _, row in df.iterrows():
    participant_id = row['Response ID']
    audiofile_indices = []
    for col in audiofile_columns:
        if pd.notna(row[col]):
            audiofile_indices.append(df.columns.get_loc(col))
    audiofile_indices.sort()

    for audiofile_idx in audiofile_indices:
        audiofile_col = df.columns[audiofile_idx]
        audiofile_value = row[audiofile_col]

        block_prss_ros_columns = df.columns[audiofile_idx + 1: audiofile_idx + 12]

        for prss_ros_col in block_prss_ros_columns:
            question_text = extract_question_text(prss_ros_col)
            score = row[prss_ros_col]

            if question_text in prss_mapping:
                subscale = prss_mapping[question_text]
            elif question_text in ros_mapping:
                subscale = ros_mapping[question_text]
            else:
                continue

            all_data.append({
                'Response ID': participant_id,
                'Audiofile': audiofile_value,
                'Subscale': subscale,
                'Score': score
            })

combined_df = pd.DataFrame(all_data)

# --- Step 5: Compute subscale means for ALL multi-item subscales ---
# Any subscale built from more than one item needs to be averaged per
# participant per audiofile BEFORE plotting/summarizing, so each participant
# contributes exactly one data point per subscale.
#   PRSS: Compatibility (2 items)
#   ROS:  Clearing_Thoughts (2 items), Relaxation_Calmness (3 items)
# Fascination, Being_Away, Extent, Attention_Restoration are single-item and
# need no averaging.
multi_item_subscales = ['Compatibility', 'Clearing_Thoughts', 'Relaxation_Calmness']

single_item_df = combined_df[~combined_df['Subscale'].isin(multi_item_subscales)]
multi_item_df  = combined_df[combined_df['Subscale'].isin(multi_item_subscales)]

multi_item_means = (
    multi_item_df
    .groupby(['Response ID', 'Audiofile', 'Subscale'])['Score']
    .mean()
    .reset_index()
)

combined_df = pd.concat([single_item_df, multi_item_means], ignore_index=True)

# --- Step 6: Define Subscales, Audiofile Order, and Colors ---
prss_subscales = ['Fascination', 'Being_Away', 'Compatibility', 'Extent']
ros_subscales  = ['Attention_Restoration', 'Clearing_Thoughts', 'Relaxation_Calmness']

audiofile_order = ['Audiofile 01', 'Audiofile 02', 'Audiofile 03']

readable = {
    'Attention_Restoration': "Attention Restoration",
    'Clearing_Thoughts':     "Clearing One's Thoughts",
    'Relaxation_Calmness':   "Relaxation and Calmness",
    'Fascination':           "Fascination",
    'Being_Away':            "Being Away",
    'Compatibility':         "Compatibility",
    'Extent':                "Extent",
}

color_map = {
    'Audiofile 01': '#2ecc71',  # soft emerald green
    'Audiofile 02': '#95a5a6',  # cool slate gray
    'Audiofile 03': '#e74c3c',  # warm coral red
}

sns.set_theme(style="whitegrid")

def make_violin_figure(subscales, combined_df, title, filename):
    fig, axes = plt.subplots(
        nrows=len(subscales), ncols=1,
        figsize=(10, 5 * len(subscales))
    )
    if len(subscales) == 1:
        axes = [axes]
    fig.suptitle(title, fontsize=14, y=1.01)

    for ax, subscale in zip(axes, subscales):
        subset = combined_df[combined_df['Subscale'] == subscale]
        sns.violinplot(
            data=subset,
            x='Audiofile', y='Score',
            hue='Audiofile',
            order=audiofile_order,
            hue_order=audiofile_order,
            palette=color_map,
            inner='point',
            width=0.45,
            saturation=0.75,
            legend=True,
            ax=ax
        )
        for patch in ax.collections:
            patch.set_alpha(0.6)

        ax.set_title(readable.get(subscale, subscale), fontsize=12)
        ax.set_xlabel('Audiofile')
        ax.set_ylabel('Score')
        ax.set_ylim(-3, 3)
        ax.axhline(0, color='black', linewidth=0.8, linestyle='--', alpha=0.5)

    plt.tight_layout()
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved: {filename}")

# --- Step 7: Generate Violin Plots ---
make_violin_figure(
    prss_subscales, combined_df,
    title='PRSS Subscale Scores by Audiofile',
    filename='prss_subscale_violin.png'
)

make_violin_figure(
    ros_subscales, combined_df,
    title='ROS Subscale Scores by Audiofile',
    filename='ros_subscale_violin.png'
)

# --- Step 8: Summary table (Mean / SD per subscale x audiofile) ---
# One row per participant per subscale per audiofile is now guaranteed by
# Step 5, so this aggregates across the N=4 participants exactly like the
# paper's Table 1 (Mean (SD)).
summary = (
    combined_df
    .groupby(['Subscale', 'Audiofile'])['Score']
    .agg(Mean='mean', SD=lambda x: np.std(x, ddof=1), N='count')
    .reset_index()
)

subscale_order = prss_subscales + ros_subscales
summary['Subscale'] = pd.Categorical(summary['Subscale'], categories=subscale_order, ordered=True)
summary = summary.sort_values(['Subscale', 'Audiofile'])

print("\n=== Summary: Mean (SD), N per subscale x audiofile ===\n")
pivot_mean = summary.pivot(index='Subscale', columns='Audiofile', values='Mean')
pivot_sd   = summary.pivot(index='Subscale', columns='Audiofile', values='SD')
pivot_n    = summary.pivot(index='Subscale', columns='Audiofile', values='N')

for subscale in subscale_order:
    row_label = readable.get(subscale, subscale)
    cells = []
    for audiofile in audiofile_order:
        m = pivot_mean.loc[subscale, audiofile]
        s = pivot_sd.loc[subscale, audiofile]
        n = pivot_n.loc[subscale, audiofile]
        cells.append(f"{m:.2f} ({s:.2f}) [N={int(n)}]")
    print(f"{row_label:28s} | " + " | ".join(cells))

# Also dump a LaTeX-ready version (Mean (SD) only, matching Table 1's format)
print("\n=== LaTeX table body (Mean (SD)) ===\n")
for subscale in subscale_order:
    row_label = readable.get(subscale, subscale)
    cells = []
    for audiofile in audiofile_order:
        m = pivot_mean.loc[subscale, audiofile]
        s = pivot_sd.loc[subscale, audiofile]
        cells.append(f"{m:.2f} ({s:.2f})")
    print(f"\\textit{{{row_label}}} & " + " & ".join(cells) + r" \\")

summary.to_csv('subscale_summary.csv', index=False)
print("\nSaved: subscale_summary.csv")